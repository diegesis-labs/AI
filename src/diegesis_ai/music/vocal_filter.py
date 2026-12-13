"""보컬 곡 필터링 → Track Manifest 생성 (`experiments/music/2_vocal_detection/vocal_detection.ipynb` 7장에서 고른 방법).

설명·실행 기록: `experiments/music/2_vocal_detection/README.md`

설계: `audio_preprocessing_manifest.md`
  1. 메타데이터 필터: 보컬 관련 태그(VOCAL_TAGS)가 있는 곡은 오디오를 보지 않고 제외
  2. 오디오 판정: 곡 전체를 10초 창으로 MuQ-MuLan 임베딩 → 보컬 점수
       보컬 점수 = cos(오디오, "vocals, singing voice") − cos(오디오, "instrumental background music")
  3. 곡 판정: 창 하나라도 점수 > THRESHOLD 이면 보컬 곡 (--agg run 이면 연속 --min-run-sec초 이상일 때만)

출력 (--out 아래):
  manifests/tracks.parquet     곡 단위: 경로, 길이, 태그, 보컬 점수 최댓값·연속 시간, is_instrumental, 제외 이유
  vocal_scores/{track_id}.npz  곡별 창 시작 시각·보컬 점수·임베딩 (임계값을 바꿀 때 --rejudge로 재추론 없이 다시 판정)

구간 분할·임베딩·BE 묶음 생성은 이 스크립트의 범위가 아니다 (분할 코드가 is_instrumental 곡을 받아서 처리).

데이터셋 (--dataset, 기본 moodtheme):
  moodtheme  autotagging_moodtheme audio-low. 곡 목록·무드 태그는 autotagging_moodtheme.tsv,
             보컬 태그 필터는 같은 곡의 raw_30s_cleantags.tsv 전체 태그(moodtheme TSV에는 무드 태그만 있음),
             음원은 TSV 경로의 .mp3를 .low.mp3로 바꾼 파일. 출력에 moodtheme_tags 열 추가
  raw_30s    raw_30s 고음질. 곡 목록·태그 모두 raw_30s_cleantags.tsv, 음원은 TSV 경로 그대로

준비: uv sync --locked --python 3.12 --group music, 시스템 ffmpeg (docs/music_setup.md)

사용 예 (레포 루트에서):
  uv run python src/diegesis_ai/music/vocal_filter.py --prefix 00/ --limit 5          # 5곡만 시험
  uv run python src/diegesis_ai/music/vocal_filter.py --prefix 00/                    # 00/ 전체 (중단돼도 이어서 실행)
  uv run python src/diegesis_ai/music/vocal_filter.py --prefix 00/ --rejudge --threshold 0.08   # 저장된 점수로 다시 판정
  uv run python src/diegesis_ai/music/vocal_filter.py --dataset raw_30s --prefix 00/  # raw_30s 고음질로 처리

기본 경로 (설계 문서의 저장 구조):
  data/meta/autotagging_moodtheme.tsv   moodtheme 곡 목록·무드 태그
  data/meta/raw_30s_cleantags.tsv       전체 태그 (보컬 태그 필터용)
  data/raw/audio/00/123.low.mp3         음원 (tar를 푼 위치. raw_30s는 00/123.mp3)
"""
import argparse, shutil, subprocess, sys, time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]   # 레포 루트 (src/diegesis_ai/music/ 위)

VOCAL_TAGS = {'instrument---voice', 'instrument---choir', 'genre---choir', 'genre---rap', 'genre---gangstarap',
              'genre---christianrap', 'genre---rapcore', 'genre---rapfrancais', 'genre---singersongwriter'}
TEXTS = ['vocals, singing voice', 'instrumental background music']
THRESHOLD = 0.0554        # experiments/music/2_vocal_detection/vocal_detection.ipynb 7장: MUSDB train Youden 임계값 (MuQ 텍스트)
SR = 24000                # MuQ-MuLan 입력 샘플링 레이트
SEG = 10.0                # 보컬 검출 창 길이 = stride (초). 재생용 구간 분할과는 무관
# 데이터셋별 기본값: 곡 목록 TSV, 보컬 태그 필터용 TSV(None이면 곡 목록 TSV의 태그), 음원 확장자
DATASETS = {
    'moodtheme': dict(tsv='data/meta/autotagging_moodtheme.tsv', tag_tsv='data/meta/raw_30s_cleantags.tsv', audio_ext='.low.mp3'),
    'raw_30s': dict(tsv='data/meta/raw_30s_cleantags.tsv', tag_tsv=None, audio_ext='.mp3'),
}

# 실행 옵션 설정
def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--dataset', choices=list(DATASETS), default='moodtheme', help='아래 세 옵션의 기본값 묶음')
    p.add_argument('--tsv', type=Path, help='곡 목록 TSV (기본: 데이터셋별)')
    p.add_argument('--tag-tsv', type=Path, help='보컬 태그 필터에 쓸 전체 태그 TSV (기본: 데이터셋별)')
    p.add_argument('--audio-ext', help="TSV 경로의 .mp3를 바꿀 확장자 (기본: moodtheme '.low.mp3', raw_30s '.mp3')")
    p.add_argument('--audio-root', type=Path, default=ROOT / 'data/raw/audio', help='TSV의 path(00/123.mp3)가 붙는 폴더')
    p.add_argument('--prefix', default='', help="이 문자열로 시작하는 path만 처리 (예: '00/')")
    p.add_argument('--out', type=Path, default=ROOT / 'data')
    p.add_argument('--threshold', type=float, default=THRESHOLD)
    p.add_argument('--agg', choices=['max', 'run'], default='max', help='max: 창 하나라도 넘으면 보컬 / run: 연속 --min-run-sec 이상')
    p.add_argument('--min-run-sec', type=float, default=20.0)
    p.add_argument('--limit', type=int, default=None, help='앞에서부터 N곡만 (시험용)')
    p.add_argument('--rejudge', action='store_true', help='추론 없이 저장된 vocal_scores로 판정·Manifest만 다시 만듦')
    p.add_argument('--device', default=None, help='기본: mps → cuda → cpu')
    args = p.parse_args()
    d = DATASETS[args.dataset]
    args.tsv = args.tsv or ROOT / d['tsv']
    if args.tag_tsv is None and d['tag_tsv']:
        args.tag_tsv = ROOT / d['tag_tsv']
    args.audio_ext = args.audio_ext or d['audio_ext']
    return args

# TSV 읽기: {track_id: (path, duration, tags)}. 태그가 여러 개면 6번째 열 이후에 탭으로 이어진다
def read_tsv(tsv):
    with open(tsv) as fh:
        next(fh)
        return {p[0]: (p[3], float(p[4]), p[5:]) for p in (line.rstrip('\n').split('\t') for line in fh)}

# 메타데이터 읽기 및 1차 필터링
def read_tracks(args):
    """audio_path는 레포 루트 기준 상대 경로로 저장 (팀원 PC에서도 같은 data/ 구조면 그대로 열림)"""
    meta = read_tsv(args.tsv)
    full_tags = read_tsv(args.tag_tsv) if args.tag_tsv else {}
    keep_subset_tags = args.dataset == 'moodtheme'
    rows, missing, no_tags = [], 0, 0
    for tid, (path, dur, tags) in meta.items():
        if not path.startswith(args.prefix):
            continue
        full = (args.audio_root / path).with_suffix('')
        full = full.with_name(full.name + args.audio_ext).resolve()   # 00/123.mp3 → 00/123.low.mp3
        if not full.exists():
            missing += 1
            continue                                   # 아직 내려받지 않은 폴더의 곡은 Manifest에서 뺀다
        rel = full.relative_to(ROOT) if full.is_relative_to(ROOT) else full
        row = dict(track_id=tid, audio_file=str(full), audio_path=str(rel), duration_tsv=dur, metadata_tags=tags)
        if args.tag_tsv:                               # 보컬 태그 필터는 전체 태그로 (없으면 가진 태그로만)
            if tid in full_tags:
                row['metadata_tags'] = full_tags[tid][2]
            else:
                no_tags += 1
        if keep_subset_tags:
            row['moodtheme_tags'] = tags
        rows.append(row)
    if missing:
        print(f'오디오 파일이 없는 {missing}곡은 제외 (--audio-root 아래에 없음)', flush=True)
    if no_tags:
        print(f'[경고] {args.tag_tsv.name}에 없는 {no_tags}곡은 {args.tsv.name}의 태그로만 보컬 태그를 확인', flush=True)
    cols = ['track_id', 'audio_file', 'audio_path', 'duration_tsv', 'metadata_tags'] + ['moodtheme_tags'] * keep_subset_tags
    df = pd.DataFrame(rows, columns=cols)
    df['vocal_tag'] = df['metadata_tags'].map(lambda t: bool(VOCAL_TAGS & set(t))).astype(bool)
    return df

# MP3를 모델이 이해할 수 있는 데이터로 변환 (오디오 파형 -> 숫자 배열)
def decode(path):
    cmd = ['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:a:0', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()

# 10초 분석 구간 설정
def window_starts(n):
    """곡 전체를 덮는 10초 창: 0, 10, 20, ... + 남는 부분이 있으면 곡 끝에 맞춘 창"""
    L = int(SEG * SR)
    if n <= L:
        return [0]
    st = list(range(0, n - L + 1, L))
    if st[-1] + L < n:
        st.append(n - L)
    return st

# MuQ-MuLan 을 이용한 보컬 검출
class Detector:
    # 모델 및 텍스트 임베딩 준비
    def __init__(self, device):
        import torch
        from muq import MuQMuLan
        self.torch = torch
        self.device = device or ('mps' if torch.backends.mps.is_available() else 'cuda' if torch.cuda.is_available() else 'cpu')
        self.model = MuQMuLan.from_pretrained('OpenMuQ/MuQ-MuLan-large').to(self.device).eval()
        with torch.no_grad():
            T = self.model(texts=TEXTS).float().cpu().numpy()
        self.T = T / np.linalg.norm(T, axis=1, keepdims=True)

    # 실제 오디오 분석
    def __call__(self, y):
        """곡 파형 → (창 시작 초, 보컬 점수, 임베딩)"""
        L = int(SEG * SR)
        y = np.pad(y, (0, max(0, L - len(y))))
        starts = window_starts(len(y))
        embs = []
        with self.torch.no_grad():
            for s in starts:   # M1 8GB에서는 배치 1이 가장 빠름. GPU면 묶어서 넣어도 된다
                x = self.torch.tensor(y[s:s + L])[None].to(self.device)
                # 10초 분량의 오디오 파형을 512차원의 임베딩으로 변환
                embs.append(self.model.mulan_module.get_audio_latents(x).float().cpu().numpy()[0])
        E = np.array(embs, np.float32)
        E /= np.linalg.norm(E, axis=1, keepdims=True)
        # 코사인 유사도 계산
        s = E @ self.T.T
        # 보컬 점수 계산(비보컬에 비해 상대적으로 보컬에 얼마나 가까운지)
        return np.array(starts) / SR, (s[:, 0] - s[:, 1]).astype(np.float32), E

# 보컬이 연속으로 검출된 시간 계산
def longest_run_sec(flags):
    best = cur = 0
    for f in flags:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best * SEG

# 곡 전체의 보컬 여부 판정
def judge(row, npz, args):
    """곡 하나의 Track Manifest 필드"""
    out = dict(vocal_score_max=np.nan, vocal_run_max_sec=np.nan, vocal_sec=np.nan, n_windows=0)
    # 보컬 태그가 존재하면 오디오 점수 없이 바로 제외
    if row.vocal_tag:
        return dict(duration_sec=row.duration_tsv, **out, is_instrumental=False, filter_reason='metadata')   # 열 순서를 오디오 판정 곡과 맞춤
    # 구간별 보컬 여부 판단
    scores = npz['scores']
    flags = scores > args.threshold
    # 곡 전체 판단 (max 방식과 run 방식)
    run = longest_run_sec(flags)
    vocal = flags.any() if args.agg == 'max' else run >= args.min_run_sec
    return dict(duration_sec=float(npz['duration']), vocal_score_max=float(scores.max()), vocal_run_max_sec=run,
                vocal_sec=float(flags.sum() * SEG), n_windows=len(scores), is_instrumental=not vocal,
                filter_reason='audio' if vocal else None)

# 결과를 안전하게 저장
def write_parquet(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp.parquet')
    df.to_parquet(tmp, index=False)
    tmp.replace(path)

# 모든 함수를 연결하는 파이프라인
def main():
    args = parse_args()
    score_dir, man_dir = args.out / 'vocal_scores', args.out / 'manifests'
    score_dir.mkdir(parents=True, exist_ok=True)
    tracks = read_tracks(args)
    if args.limit:
        tracks = tracks.head(args.limit)
    if tracks.empty:
        sys.exit(f'대상 곡이 없습니다. --tsv, --audio-root, --prefix를 확인하세요. (audio-root: {args.audio_root})')
    print(f'대상 {len(tracks)}곡 | 메타데이터로 제외 {int(tracks.vocal_tag.sum())}곡 | 임계값 {args.threshold} | 집계 {args.agg}', flush=True)

    # 1) 오디오 판정이 필요한 곡만 추론 (이미 점수가 있으면 건너뜀)
    todo = [r for r in tracks.itertuples() if not r.vocal_tag and not (score_dir / f'{r.track_id}.npz').exists()]
    if todo and args.rejudge:
        sys.exit(f'--rejudge인데 점수가 없는 곡이 {len(todo)}개 있습니다. --rejudge 없이 먼저 실행하세요.')
    if todo:
        if shutil.which('ffmpeg') is None:
            sys.exit('ffmpeg를 찾을 수 없습니다. docs/music_setup.md를 참고해 설치하세요 (macOS: brew install ffmpeg).')
        det = Detector(args.device)
        t_start = time.time()
        for i, r in enumerate(todo, 1):
            try:
                y = decode(r.audio_file)
            except subprocess.CalledProcessError as e:
                print(f'  [건너뜀] {r.track_id}: 디코딩 실패 {e.stderr[:200]!r}', flush=True)
                continue
            starts, scores, E = det(y)
            np.savez(score_dir / f'{r.track_id}.npz', starts=starts, scores=scores, emb=E, duration=len(y) / SR)
            if i % 10 == 0 or i == len(todo):
                el = time.time() - t_start
                print(f'  {i}/{len(todo)}곡 | {el / 60:.1f}분 경과 | 남은 시간 약 {el / i * (len(todo) - i) / 60:.0f}분', flush=True)

    # 2) Track Manifest 생성
    rows = []
    for r in tracks.itertuples():
        f = score_dir / f'{r.track_id}.npz'
        if not r.vocal_tag and not f.exists():
            continue                                   # 디코딩 실패 곡
        npz = np.load(f) if f.exists() else None
        rows.append(dict(track_id=r.track_id, audio_path=r.audio_path, metadata_tags=list(r.metadata_tags),
                         **judge(r, npz, args), detector='muq-mulan-text', threshold=args.threshold,
                         agg=args.agg if args.agg == 'max' else f'run>={args.min_run_sec:g}s',
                         **({'moodtheme_tags': list(r.moodtheme_tags)} if 'moodtheme_tags' in tracks.columns else {})))
    tdf = pd.DataFrame(rows)
    write_parquet(tdf, man_dir / 'tracks.parquet')

    reason = tdf['filter_reason'].value_counts().to_dict()
    kept = tdf[tdf.is_instrumental]
    print(f"완료: {len(tdf)}곡 중 Instrumental {len(kept)}곡 ({kept.duration_sec.sum() / 3600:.1f}시간) | "
          f"제외: 메타데이터 {reason.get('metadata', 0)}곡, 오디오 {reason.get('audio', 0)}곡")
    print(f'→ {man_dir / "tracks.parquet"}')


if __name__ == '__main__':
    main()
