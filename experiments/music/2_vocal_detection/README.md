# 보컬 곡 검출·제외 (Issue #2)

- 관련 Issue: #2 (음원 세그먼트 준비 중 보컬 곡 제외 단계)
- 노트북: [`vocal_detection.ipynb`](vocal_detection.ipynb)
- 적용 코드: [`src/diegesis_ai/music/vocal_filter.py`](../../../src/diegesis_ai/music/vocal_filter.py) (사용법은 아래 [적용 스크립트](#적용-스크립트))

## 목적

소설 BGM에는 보컬이 없는 곡만 쓴다. 검색된 10초 구간에 보컬이 없어도 원곡을 재생하다 보컬이 나올 수 있으므로, 보컬이 있는 곡을 **곡째로** 데이터셋에서 뺀다. 이 단계의 출력(`tracks.parquet`의 `is_instrumental`)이 구간 분할·임베딩 파이프라인(#12)의 입력이 된다.

## 방법

후보 검출 방법을 적은 데이터로 비교했다.

- 정답이 있는 데이터: MUSDB18 7초 샘플 (원곡 = 보컬 있음, 반주 = 보컬 없음)
- 정답이 없는 데이터: MTG-Jamendo raw_30s `00/`에서 무작위 60곡 (보컬 태그 곡 20곡을 대리 정답으로 사용)
- 후보: Essentia voice/instrumental(설계 문서 후보), MuQ-MuLan 텍스트 점수, MuQ-MuLan 임베딩 + 선형분류, AST. Demucs는 너무 느려 MUSDB 확인까지만 했다.
- 곡 판정: 곡 전체를 10초 창으로 보고 창 점수의 최댓값으로 판정. 임계값은 MUSDB train의 Youden 기준.

## 결과

| 방법 (Youden 기준 · 최댓값) | MUSDB AUC | Instrumental 정밀도 (MUSDB) | 태그 곡 검출 (/20) | 60곡 중 남는 곡 | 처리 시간/음원 길이 |
| --- | --- | --- | --- | --- | --- |
| Essentia | 0.831 | 0.821 | 17 | 34 | 0.025 |
| **MuQ 텍스트** | **0.998** | **1.000** | **19** | 25 | 0.154 |
| MuQ 선형분류 | 0.998 | 0.960 | 16 | 34 | 0.154 |
| AST | 0.798 | 0.667 | 16 | 37 | 0.094 |

**선택**: 보컬 관련 태그 필터 → MuQ-MuLan 텍스트 점수(`cos(오디오, "vocals, singing voice") − cos(오디오, "instrumental background music")`), 임계값 0.0554, 창 하나라도 넘으면 보컬 곡.
정답 데이터와 태그 곡 양쪽에서 보컬을 가장 잘 잡고, 검색에 쓸 임베딩 모델과 같은 모델이다. 대신 가장 많이 뺀다.

## 실제 데이터 적용

| 데이터 | 곡 수 | Instrumental | 태그로 제외 | 오디오로 제외 |
| --- | --- | --- | --- | --- |
| raw_30s 00/ | 586 | 252곡 (15.0시간) | 39 | 295 |
| autotagging_moodtheme audio-low 00/ (raw_30s 00/의 부분집합) | 202 | 114곡 (5.9시간) | 8 | 80 |

설정과 경계선 곡 분포, M1 실행 메모는 아래 [8. 실행 기록](#8-실행-기록)에 있다.

## 검증 범위와 한계

- Jamendo 곡에는 사람이 확인한 정답이 없다. Jamendo에서의 정확도는 보컬 태그 곡(대리 정답)으로만 확인했다.
- 설정이 제외 쪽으로 기울어 있다. 오디오 판정 547곡 중 55곡이 임계값 근처(0.04~0.07)다. 너무 많이 빠진다고 판단되면 재추론 없이 `--rejudge`로 임계값이나 집계 방식(`--agg run`)만 바꿔 다시 판정할 수 있다.
- 노트북은 Python 3.11 별도 환경에서 실행했다. 스크립트는 레포 공통 환경(Python 3.12, `--group music`)에서도 같은 점수를 냈다([3. 준비](#3-준비)).
- audio-low와 고음질의 판정이 갈리는 곡이 있다(2곡 중 1곡, [8. 실행 기록](#8-실행-기록)). 00/ 전체 비교는 아직이다.
- 아직 하지 않은 것: 청취로 판정 결과를 표본 검수하기, 00/ 외 폴더에 적용하기.

## 적용 스크립트

MTG-Jamendo 원곡 중 **보컬이 있는 곡을 통째로 제외**하고, 곡마다 판정 결과를 담은 Track Manifest(`tracks.parquet`)를 만든다. 설계는 `음악 데이터 전처리: 보컬 필터링 및 Manifest 설계` 문서를 따른다.

구간 분할, 구간 임베딩, 백엔드 산출물 묶음 생성은 이 스크립트의 범위가 아니다. 분할 코드가 이 스크립트의 결과를 받아서 처리한다(7장).

### 1. 하는 일

```mermaid
flowchart LR
    A[TSV 메타데이터] --> B{보컬 태그?}
    B -- 있음 --> X[제외: metadata]
    B -- 없음 --> C[원곡 전체를 10초 창으로 MuQ-MuLan 임베딩]
    C --> D[창마다 보컬 점수]
    D --> E{점수 > 임계값인 창이 하나라도?}
    E -- 예 --> Y[제외: audio]
    E -- 아니오 --> F[Instrumental]
    X --> G[tracks.parquet]
    Y --> G
    F --> G
```

1. **메타데이터 필터**: 보컬 관련 태그(`instrument---voice`, `genre---rap` 등 9개)가 붙은 곡은 오디오를 보지 않고 바로 제외한다.
2. **오디오 판정**: 나머지 곡은 처음부터 끝까지 10초 창으로 나눈다. 곡 끝에 10초가 안 되는 부분이 남으면 끝에 맞춘 창을 하나 더 넣는다. 창마다 다음 점수를 계산한다.
   `보컬 점수 = cos(오디오, "vocals, singing voice") − cos(오디오, "instrumental background music")`
3. **곡 판정**: 점수가 임계값 `0.0554`를 넘는 창이 **하나라도** 있으면 보컬 곡으로 본다(`--agg max`).

임계값과 집계 방식은 노트북 7장의 결론이다. MUSDB18 정답 데이터에서 Youden 기준으로 정했다.
여기서 10초 창은 **보컬 검출용**이다. 재생·검색에 쓸 구간을 어떻게 나눌지와는 관계없다.

### 2. 설계 문서 대비 점검

| 설계 문서 요구사항 | 이 스크립트 | 비고 |
|---|---|---|
| 보컬 태그 곡 우선 제외 | ✅ `VOCAL_TAGS` | `filter_reason='metadata'` |
| 사전학습 Voice/Instrumental 분류기 | ✅ (모델은 변경) | 후보였던 Essentia 대신 MuQ-MuLan 텍스트 점수를 쓴다. 실험에서 정답 데이터 AUC가 Essentia 0.831, MuQ 0.998이었다. 검색에 쓸 임베딩 모델과 같은 모델이다. |
| 곡 **전체**를 분석 | ✅ | 앞부분만 보지 않는다. 끝 자투리도 창 하나로 덮는다. |
| 평균 대신 최댓값/연속 검출 시간 | ✅ `--agg max` (기본), `--agg run --min-run-sec 20` | 두 값 모두 `tracks.parquet`에 저장한다. |
| Instrumental Precision 우선 | ✅ | max 집계는 보컬이 잠깐만 나와도 제외한다(보수적). MUSDB test에서 Instrumental 정밀도 1.000. |
| 점수를 확률로 단정하지 않음 | ✅ | 점수는 두 문장과의 유사도 차이일 뿐이다. 판정은 임계값으로만 한다. |
| 연속 점수 저장, 임계값 변경 시 재추론 최소화 | ✅ | `vocal_scores/{track_id}.npz`(창 시각·점수·임베딩)와 `--rejudge` |
| 저장 구조 `data/raw/audio`, `data/manifests` | ✅ | 기본 경로가 이 구조다. |

**한계**: Jamendo 곡에는 사람이 확인한 정답이 없다. 실제 Jamendo 곡에서의 정확도는 보컬 태그 곡(대리 정답)으로만 확인했다. 노트북 60곡 실험에서는 60곡 중 35곡이 제외됐다. 처음엔 제외가 많은 쪽으로 기우는 설정이다. 결과가 너무 빡빡하면 `--rejudge`로 임계값만 올려 다시 판정한다(아래 5장).

### 3. 준비

```bash
uv sync --locked --python 3.12 --group music   # 레포 루트에서
```

음악팀 공통 환경([docs/music_setup.md](../../../docs/music_setup.md))에 이 스크립트가 쓰는 `pandas`가 들어 있다. 오디오 디코딩에는 시스템 `ffmpeg`가 필요하다(macOS: `brew install ffmpeg`). 없으면 추론을 시작하기 전에 안내 메시지를 출력하고 멈춘다(`--rejudge`는 ffmpeg 없이 된다).

노트북을 돌린 환경(Python 3.11, `transformers==4.46.3`), 이전 레포 환경(Python 3.13), 현재 레포 환경(Python 3.12, torch 2.15.0, `transformers==4.57.6`)에서 같은 곡의 보컬 점수가 같았다. 현재 환경에서는 audio-low 2곡(`track_0012100`, `track_0013400`)의 최댓값이 0.134, 0.140으로 8장의 기록과 같았다.

데이터는 레포에 올리지 않는다(`.gitignore`의 `/data/*`). 각자 아래 위치에 둔다.

```text
data/
├── meta/autotagging_moodtheme.tsv   # mood/theme 서브셋 곡 목록·무드 태그
├── meta/raw_30s_cleantags.tsv       # 전체 태그 (보컬 태그 필터용)
└── raw/audio/00/7400.low.mp3 ...    # autotagging_moodtheme audio-low tar(00, 01 …)를 푼 폴더
```

**데이터셋 (`--dataset`)**: 프로젝트가 쓰는 것은 mood/theme 서브셋이라 기본값이 `moodtheme`이다.

| | `moodtheme` (기본) | `raw_30s` |
|---|---|---|
| 곡 목록 (`--tsv`) | `data/meta/autotagging_moodtheme.tsv` | `data/meta/raw_30s_cleantags.tsv` |
| 보컬 태그 필터 (`--tag-tsv`) | `data/meta/raw_30s_cleantags.tsv`의 같은 곡 전체 태그 | 곡 목록 TSV의 태그 |
| 음원 (`--audio-ext`) | TSV 경로 `00/7400.mp3` → `00/7400.low.mp3` | TSV 경로 그대로 |
| 추가 열 | `moodtheme_tags` | 없음 |

moodtheme TSV에는 무드·테마 태그만 있어서 `instrument---voice`, `genre---rap` 같은 보컬 태그로 거를 수 없다. 그래서 같은 트랙 ID의 전체 태그를 `raw_30s_cleantags.tsv`에서 가져와 거른다. moodtheme 18,486곡 모두 cleantags에 있다. 없는 곡이 있으면 경고를 출력하고 무드 태그로만 확인한다.

태그 TSV는 태그 이름을 정리한 `raw_30s_cleantags.tsv`를 쓴다. 구간 임베딩 파이프라인(#12)이 쓰는 `raw_30s.tsv`와 곡 목록·경로는 같지만 태그가 조금 달라서, 00/에서 보컬 태그 곡이 cleantags 39곡, raw_30s 37곡이다. 8장의 실행 기록은 cleantags 기준이다.

다른 위치에 있으면 `--tsv`, `--tag-tsv`, `--audio-root`로 지정한다. 오디오 파일이 없는 곡(아직 내려받지 않은 폴더)은 자동으로 건너뛰고, 건너뛴 곡 수를 출력한다.

### 4. 실행

레포 루트에서 실행한다.

```bash
# 1) 5곡으로 시험 (MuQ 모델 첫 다운로드 포함)
uv run python src/diegesis_ai/music/vocal_filter.py --prefix 00/ --limit 5

# 2) 내려받은 곡 전체 처리. 중단돼도 다시 실행하면 점수가 있는 곡은 건너뛰고 이어서 한다
uv run python src/diegesis_ai/music/vocal_filter.py

# raw_30s 고음질로 처리할 때
uv run python src/diegesis_ai/music/vocal_filter.py --dataset raw_30s --prefix 00/
```

- **점수 캐시는 트랙 ID로만 찾는다.** 같은 `--out`에 다른 음질로 만든 `vocal_scores/{track_id}.npz`가 있으면 그 점수를 그대로 쓴다. 음질을 바꿔 다시 판정하려면 `--out`을 따로 둔다.

- **소요 시간**: 노트북 측정에서 M1(8GB, MPS) 기준 MuQ 추론 시간은 곡 길이의 약 15%였다(RTF 0.154). 00/ 폴더(586곡, 37.8시간)라면 태그 제외 곡을 빼고 대략 5~6시간이다. CUDA GPU에서는 훨씬 빠르다.
- **`--prefix`는 처리 범위만 줄이는 옵션이다.** Manifest는 실행할 때마다 *그 실행의 대상 곡*으로 새로 쓴다. 00/, 01/을 `--prefix`로 따로 돌렸다면 마지막에 `--prefix` 없이 한 번 더 실행해야 Manifest에 전체 곡이 들어간다. 이때 점수는 이미 있으므로 추론하지 않는다.

### 5. 임계값·집계 방식 바꾸기 (재추론 없음)

```bash
uv run python src/diegesis_ai/music/vocal_filter.py --rejudge --threshold 0.08        # 덜 엄격하게
uv run python src/diegesis_ai/music/vocal_filter.py --rejudge --agg run --min-run-sec 20   # 20초 이상 연속일 때만 보컬
```

`tracks.parquet`의 `vocal_score_max`, `vocal_run_max_sec`를 보면 임계값을 바꿨을 때 몇 곡이 바뀔지 미리 셀 수 있다. 사용한 설정은 `threshold`, `agg` 열에 남는다.

### 6. 출력

#### `data/manifests/tracks.parquet` — 곡 단위 (처리한 모든 곡)

| 열 | 설명 |
|---|---|
| `track_id` | 예: `track_0001100` |
| `audio_path` | 원곡 경로. 레포 안에 있으면 레포 루트 기준 상대 경로(`data/raw/audio/00/1100.mp3`) |
| `metadata_tags` | 원래 태그 목록 |
| `duration_sec` | 곡 길이(초). 오디오 판정 곡은 실제 디코딩 길이, 태그 제외 곡은 TSV 값 |
| `vocal_score_max` | 창 점수의 최댓값 (태그 제외 곡은 NaN) |
| `vocal_run_max_sec` | 임계값을 넘은 창이 가장 길게 이어진 시간 |
| `vocal_sec` | 임계값을 넘은 창 수 × 10초 |
| `n_windows` | 분석한 창 수 |
| `is_instrumental` | **True면 사용 가능한 곡** |
| `filter_reason` | `metadata` / `audio` / 없음(통과) |
| `detector`, `threshold`, `agg` | 판정에 쓴 설정 |

디코딩에 실패한 곡은 경고만 출력하고 Manifest에서 빠진다. 제외된 곡도 판정 기록으로 남기므로, 쓰는 쪽에서 `is_instrumental`로 거른다.

#### `data/vocal_scores/{track_id}.npz` — 재판정용 캐시

`starts`(창 시작 초), `scores`, `emb`, `duration`이다. 끝에 맞춘 검출 전용 창도 들어 있다. 지우면 다음 실행 때 그 곡을 다시 추론한다.

### 7. 분할 코드에 넘길 때

이 스크립트는 **곡을 고르는 단계**만 맡는다. 분할 코드와는 아래만 맞추면 된다.

1. **입력은 `tracks.parquet`의 `is_instrumental == True` 곡만.** 분할 코드에서 보컬 판정을 다시 하지 않는다.
   ```python
   tracks = pd.read_parquet('data/manifests/tracks.parquet')
   tracks = tracks[tracks.is_instrumental]
   ```
2. **원곡과 길이**: 원곡은 `audio_path`(레포 루트 기준 상대 경로)로 연다. `duration_sec`는 ffmpeg로 실제 디코딩한 길이다.
3. **곡 ID**: `track_id`는 Jamendo의 트랙 ID로 만들므로 다시 실행해도 바뀌지 않는다. 백엔드 규격([BE `docs/AI_CONTRACT.md`](https://github.com/diegesis-labs/BE/blob/main/docs/AI_CONTRACT.md) 2절)은 같은 곡을 다시 처리해도 곡 ID가 같기를 요구하므로, 묶음에서도 이 값을 그대로 쓰는 것을 권한다.
4. **(선택) 임베딩 재사용**: `vocal_scores/*.npz`의 `emb`에는 0, 10, 20…초에서 시작하는 10초 창의 MuQ-MuLan 임베딩(512차원, L2 정규화)이 들어 있다. 분할이 10초·stride 10초이고 조건(24kHz mono, `OpenMuQ/MuQ-MuLan-large`, ffmpeg 디코딩)이 같다면 재추론 없이 가져다 쓸 수 있다. `starts`가 10의 배수가 아닌 창은 끝에 맞춘 검출 전용 창이므로 빼야 한다. 10초 입력에서는 `model(wavs=x)`와 이 스크립트의 `get_audio_latents(x)`가 같은 값이다. 다른 리샘플러(librosa 등)를 쓰면 값이 미세하게 다를 수 있으니, 한 인덱스 안에서는 한 방식으로 통일한다.

### 8. 실행 기록

#### raw_30s 00/ 전체 (586곡, 2026-12-07)

설정은 기본값이다. 임계값 `0.0554`, `--agg max`, 오디오는 `raw_30s_audio-00.tar`를 푼 `00/`이다.

| 구분 | 곡 수 | 비율 |
|---|---|---|
| **Instrumental (`is_instrumental`)** | **252곡 (15.0시간)** | 43% |
| 보컬 태그로 제외 (`metadata`) | 39곡 | 7% |
| 오디오 점수로 제외 (`audio`) | 295곡 | 50% |

디코딩에 실패한 곡은 없다. 오디오로 판정한 547곡은 모두 `vocal_scores/`에 점수가 있다.

**경계선 곡**
- 오디오 판정 547곡 중 55곡은 `vocal_score_max`가 0.04~0.07이다. 임계값 근처라서 임계값을 조금만 바꿔도 판정이 바뀔 수 있다.
- 오디오로 제외된 295곡 중 38곡은 임계값을 넘은 창이 하나(10초)뿐이다. 233곡은 20초 이상 연속으로 넘었다(`vocal_run_max_sec >= 20`).
- 제외가 너무 많다고 판단되면 `--rejudge --agg run --min-run-sec 20` 등으로 다시 판정한다(5장).

**실행 메모 (M1 8GB)**
- 한 프로세스로 오래 돌리면 처리할수록 느려졌다. 10곡에 3.5분이던 것이 8.5분까지 늘었고, 스왑이 차서 Claude Code 백그라운드 실행은 세 번 강제 종료됐다.
- 터미널에서 `--limit`을 10곡씩 늘려 가며 프로세스를 다시 시작하게 하니 끝까지 돌았다. 모델을 다시 불러오는 시간까지 포함해 곡당 약 37초였다.
  ```bash
  for n in $(seq 10 10 590); do
    uv run python src/diegesis_ai/music/vocal_filter.py --prefix 00/ --limit $n || break
  done
  ```
- 터미널에 반복해서 나오는 `trust_remote_code ... is ignored`(모델 불러올 때)와 `MallocStackLogging: can't turn off ...`(ffmpeg 실행 때)는 결과와 무관한 경고다.

#### autotagging_moodtheme audio-low 00/ (202곡, 2026-12-08)

프로젝트에서 실제로 쓰는 데이터는 MTG-Jamendo의 mood/theme 서브셋이다. `autotagging_moodtheme_audio-low-00.tar`의 202곡은 모두 위 raw_30s 00/ 586곡에 들어 있는 곡이다(트랙 ID 기준으로 확인). 그래서 다시 추론하지 않고 raw_30s 판정에서 이 202곡만 골라 팀 공유용 묶음 `vocal_filter_moodtheme00_20261208.zip`(Google Drive `diegesis/Reference`)을 만들었다.

- `manifests/tracks.parquet`: 202곡. 열은 위와 같고 무드·테마 태그 `moodtheme_tags` 열을 더했다. `audio_path`는 audio-low 파일(`data/raw/audio/00/7400.low.mp3`)을 가리킨다.
- `vocal_scores/`: 오디오로 판정한 194곡.
- 판정, `duration_sec`, 점수·임베딩은 같은 곡의 고음질(raw_30s) 오디오 기준이다. audio-low로 다시 뽑은 임베딩과는 미세하게 다를 수 있다.

| 구분 | 곡 수 |
|---|---|
| **Instrumental (`is_instrumental`)** | **114곡 (5.9시간)** |
| 보컬 태그로 제외 (`metadata`) | 8곡 |
| 오디오 점수로 제외 (`audio`) | 80곡 |

**audio-low와 고음질의 판정 차이 (확인 중)**: 스크립트를 moodtheme audio-low 파일로 직접 돌려 2곡을 고음질 점수와 비교했다.

| 곡 | 고음질 점수 최댓값 | audio-low 점수 최댓값 | 판정 |
|---|---|---|---|
| `track_0012100` | 0.106 | 0.134 | 둘 다 보컬 |
| `track_0013400` | 0.003 | 0.140 | 고음질은 통과, audio-low는 제외 |

두 파일의 파형은 거의 같고(10초 구간 상관 0.9995) 음량만 audio-low가 0.707배다. 음량을 √2배로 맞춰도 점수가 그대로여서, 점수 차이는 음량이 아니라 압축 차이에서 온 것으로 보인다. 같은 파일을 다시 돌리면 점수가 정확히 같다(MPS에서 결정적). 2곡만 본 결과라 00/ 전체에서 판정이 얼마나 갈리는지는 아직 모른다.
