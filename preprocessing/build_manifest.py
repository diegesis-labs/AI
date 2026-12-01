"""보컬 필터링 + Track/Segment Manifest 생성 (`experiments/vocal_detection/음원 보컬 검출 실험.ipynb` 7장에서 고른 방법).

설계: `audio_preprocessing_manifest.md`
  1. 메타데이터 필터: 보컬 관련 태그(VOCAL_TAGS)가 있는 곡은 오디오를 보지 않고 제외
  2. 오디오 판정: 곡 전체를 10초 창으로 MuQ-MuLan 임베딩 → 보컬 점수
       보컬 점수 = cos(오디오, "vocals, singing voice") − cos(오디오, "instrumental background music")
  3. 곡 판정: 창 하나라도 점수 > THRESHOLD 이면 보컬 곡 (--agg run 이면 연속 --min-run-sec초 이상일 때만)

출력 (--out 아래):
  manifests/tracks.parquet     곡 단위: 경로, 길이, 태그, 보컬 점수 최댓값·연속 시간, is_instrumental, 제외 이유
  manifests/segments.parquet   Instrumental 곡만: 10초 구간 (길이·stride 10초, 끝의 10초 미만은 버림)
  embeddings/muqmulan_10s.parquet  segments의 MuQ-MuLan 512차원 임베딩 (검출 때 계산한 것을 그대로 저장)
  vocal_scores/{track_id}.npz  곡별 창 시작 시각·보컬 점수·임베딩 (임계값을 바꿀 때 --rejudge로 재추론 없이 다시 판정)

사용 예 (레포 루트에서):
  python preprocessing/build_manifest.py --prefix 00/ --limit 5          # 5곡만 시험
  python preprocessing/build_manifest.py --prefix 00/                    # 00/ 전체 (중단돼도 이어서 실행)
  python preprocessing/build_manifest.py --prefix 00/ --rejudge --threshold 0.08   # 저장된 점수로 다시 판정

기본 경로 (설계 문서의 저장 구조):
  data/meta/raw_30s_cleantags.tsv   MTG-Jamendo 메타데이터
  data/raw/audio/00/123.mp3         원곡 (raw_30s tar를 푼 위치)
"""
import argparse, json, subprocess, sys, time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]   # 레포 루트

VOCAL_TAGS = {'instrument---voice', 'instrument---choir', 'genre---choir', 'genre---rap', 'genre---gangstarap',
              'genre---christianrap', 'genre---rapcore', 'genre---rapfrancais', 'genre---singersongwriter'}
TEXTS = ['vocals, singing voice', 'instrumental background music']
THRESHOLD = 0.0554        # experiments/vocal_detection 노트북 7장: MUSDB train Youden 임계값 (MuQ 텍스트)
SR = 24000                # MuQ-MuLan 입력 샘플링 레이트
SEG = 10.0                # 구간 길이 = stride (초)


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--tsv', type=Path, default=ROOT / 'data/meta/raw_30s_cleantags.tsv')
    p.add_argument('--audio-root', type=Path, default=ROOT / 'data/raw/audio', help='TSV의 path(00/123.mp3)가 붙는 폴더')
    p.add_argument('--prefix', default='', help="이 문자열로 시작하는 path만 처리 (예: '00/')")
    p.add_argument('--out', type=Path, default=ROOT / 'data')
    p.add_argument('--threshold', type=float, default=THRESHOLD)
    p.add_argument('--agg', choices=['max', 'run'], default='max', help='max: 창 하나라도 넘으면 보컬 / run: 연속 --min-run-sec 이상')
    p.add_argument('--min-run-sec', type=float, default=20.0)
    p.add_argument('--limit', type=int, default=None, help='앞에서부터 N곡만 (시험용)')
    p.add_argument('--rejudge', action='store_true', help='추론 없이 저장된 vocal_scores로 판정·Manifest만 다시 만듦')
    p.add_argument('--device', default=None, help='기본: mps → cuda → cpu')
    return p.parse_args()


def read_tracks(tsv, audio_root, prefix):
    rows = []
    with open(tsv) as fh:
        next(fh)
        for line in fh:
            p = line.rstrip('\n').split('\t')
            if not p[3].startswith(prefix):
                continue
            rows.append(dict(track_id=p[0], audio_path=str(audio_root / p[3]), duration_tsv=float(p[4]), metadata_tags=p[5:]))
    df = pd.DataFrame(rows)
    df['vocal_tag'] = df['metadata_tags'].map(lambda t: bool(VOCAL_TAGS & set(t)))
    return df


def decode(path):
    import static_ffmpeg
    static_ffmpeg.add_paths()
    cmd = ['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:a:0', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def window_starts(n):
    """곡 전체를 덮는 10초 창: 0, 10, 20, ... + 남는 부분이 있으면 곡 끝에 맞춘 창"""
    L = int(SEG * SR)
    if n <= L:
        return [0]
    st = list(range(0, n - L + 1, L))
    if st[-1] + L < n:
        st.append(n - L)
    return st


class Detector:
    def __init__(self, device):
        import torch
        from muq import MuQMuLan
        self.torch = torch
        self.device = device or ('mps' if torch.backends.mps.is_available() else 'cuda' if torch.cuda.is_available() else 'cpu')
        self.model = MuQMuLan.from_pretrained('OpenMuQ/MuQ-MuLan-large').to(self.device).eval()
        with torch.no_grad():
            T = self.model(texts=TEXTS).float().cpu().numpy()
        self.T = T / np.linalg.norm(T, axis=1, keepdims=True)

    def __call__(self, y):
        """곡 파형 → (창 시작 초, 보컬 점수, 임베딩)"""
        L = int(SEG * SR)
        y = np.pad(y, (0, max(0, L - len(y))))
        starts = window_starts(len(y))
        embs = []
        with self.torch.no_grad():
            for s in starts:   # M1 8GB에서는 배치 1이 가장 빠름. GPU면 묶어서 넣어도 된다
                x = self.torch.tensor(y[s:s + L])[None].to(self.device)
                embs.append(self.model.mulan_module.get_audio_latents(x).float().cpu().numpy()[0])
        E = np.array(embs, np.float32)
        E /= np.linalg.norm(E, axis=1, keepdims=True)
        s = E @ self.T.T
        return np.array(starts) / SR, (s[:, 0] - s[:, 1]).astype(np.float32), E


def longest_run_sec(flags):
    best = cur = 0
    for f in flags:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best * SEG


def judge(row, npz, args):
    """곡 하나의 Track Manifest 필드"""
    out = dict(vocal_score_max=np.nan, vocal_run_max_sec=np.nan, vocal_sec=np.nan, n_windows=0)
    if row.vocal_tag:
        return dict(out, duration_sec=row.duration_tsv, is_instrumental=False, filter_reason='metadata')
    scores = npz['scores']
    flags = scores > args.threshold
    run = longest_run_sec(flags)
    vocal = flags.any() if args.agg == 'max' else run >= args.min_run_sec
    return dict(duration_sec=float(npz['duration']), vocal_score_max=float(scores.max()), vocal_run_max_sec=run,
                vocal_sec=float(flags.sum() * SEG), n_windows=len(scores), is_instrumental=not vocal,
                filter_reason='audio' if vocal else None)


def write_parquet(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp.parquet')
    df.to_parquet(tmp, index=False)
    tmp.replace(path)


def main():
    args = parse_args()
    score_dir, man_dir, emb_dir = args.out / 'vocal_scores', args.out / 'manifests', args.out / 'embeddings'
    score_dir.mkdir(parents=True, exist_ok=True)
    tracks = read_tracks(args.tsv, args.audio_root, args.prefix)
    if args.limit:
        tracks = tracks.head(args.limit)
    print(f'대상 {len(tracks)}곡 | 메타데이터로 제외 {int(tracks.vocal_tag.sum())}곡 | 임계값 {args.threshold} | 집계 {args.agg}', flush=True)

    # 1) 오디오 판정이 필요한 곡만 추론 (이미 점수가 있으면 건너뜀)
    todo = [r for r in tracks.itertuples() if not r.vocal_tag and not (score_dir / f'{r.track_id}.npz').exists()]
    if todo and args.rejudge:
        sys.exit(f'--rejudge인데 점수가 없는 곡이 {len(todo)}개 있습니다. --rejudge 없이 먼저 실행하세요.')
    if todo:
        det = Detector(args.device)
        t_start = time.time()
        for i, r in enumerate(todo, 1):
            try:
                y = decode(r.audio_path)
            except subprocess.CalledProcessError as e:
                print(f'  [건너뜀] {r.track_id}: 디코딩 실패 {e.stderr[:200]!r}', flush=True)
                continue
            starts, scores, E = det(y)
            np.savez(score_dir / f'{r.track_id}.npz', starts=starts, scores=scores, emb=E, duration=len(y) / SR)
            if i % 10 == 0 or i == len(todo):
                el = time.time() - t_start
                print(f'  {i}/{len(todo)}곡 | {el / 60:.1f}분 경과 | 남은 시간 약 {el / i * (len(todo) - i) / 60:.0f}분', flush=True)

    # 2) Track Manifest
    rows = []
    for r in tracks.itertuples():
        f = score_dir / f'{r.track_id}.npz'
        if not r.vocal_tag and not f.exists():
            continue                                   # 디코딩 실패 곡
        npz = np.load(f) if f.exists() else None
        rows.append(dict(track_id=r.track_id, audio_path=r.audio_path, metadata_tags=list(r.metadata_tags),
                         **judge(r, npz, args), detector='muq-mulan-text', threshold=args.threshold,
                         agg=args.agg if args.agg == 'max' else f'run>={args.min_run_sec:g}s'))
    tdf = pd.DataFrame(rows)
    write_parquet(tdf, man_dir / 'tracks.parquet')

    # 3) Segment Manifest + 임베딩 (Instrumental 곡만, 10초 구간·stride 10초, 끝의 10초 미만 버림)
    segs, embs = [], []
    for r in tdf[tdf.is_instrumental].itertuples():
        npz = np.load(score_dir / f'{r.track_id}.npz')
        for k, st in enumerate(npz['starts']):
            if st % SEG != 0 or st + SEG > r.duration_sec + 1e-6:
                continue                               # 끝에 맞춘 창(검출 전용)은 구간에서 뺀다
            sid = f'{r.track_id}_{k:04d}'
            segs.append(dict(segment_id=sid, track_id=r.track_id, start_sec=float(st), end_sec=float(st + SEG)))
            embs.append(dict(segment_id=sid, track_id=r.track_id, embedding=npz['emb'][k].tolist()))
    write_parquet(pd.DataFrame(segs, columns=['segment_id', 'track_id', 'start_sec', 'end_sec']), man_dir / 'segments.parquet')
    write_parquet(pd.DataFrame(embs, columns=['segment_id', 'track_id', 'embedding']), emb_dir / 'muqmulan_10s.parquet')

    reason = tdf['filter_reason'].value_counts().to_dict()
    kept = tdf[tdf.is_instrumental]
    print(f"완료: {len(tdf)}곡 중 Instrumental {len(kept)}곡 ({kept.duration_sec.sum() / 3600:.1f}시간) | "
          f"제외: 메타데이터 {reason.get('metadata', 0)}곡, 오디오 {reason.get('audio', 0)}곡 | 구간 {len(segs)}개")
    print(f'→ {man_dir / "tracks.parquet"}, {man_dir / "segments.parquet"}, {emb_dir / "muqmulan_10s.parquet"}')


if __name__ == '__main__':
    main()
