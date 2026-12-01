# 보컬 곡 필터링 + Manifest 생성 (`build_manifest.py`)

MTG-Jamendo 원곡 중 **보컬이 있는 곡을 통째로 제외**하고, 남은 Instrumental 곡으로 Track/Segment Manifest와 10초 구간 임베딩을 만든다.
설계는 `음악 데이터 전처리: 보컬 필터링 및 Manifest 설계` 문서를 따르고, 검출 방법을 고른 근거는 `experiments/vocal_detection/음원 보컬 검출 실험.ipynb`에 있다.

## 1. 하는 일

```mermaid
flowchart LR
    A[TSV 메타데이터] --> B{보컬 태그?}
    B -- 있음 --> X[제외: metadata]
    B -- 없음 --> C[원곡 전체를 10초 창으로 MuQ-MuLan 임베딩]
    C --> D[창마다 보컬 점수]
    D --> E{점수 > 임계값인 창이 하나라도?}
    E -- 예 --> Y[제외: audio]
    E -- 아니오 --> F[Instrumental]
    F --> G[segments.parquet + 임베딩 저장]
```

1. **메타데이터 필터**: 보컬 관련 태그(`instrument---voice`, `genre---rap` 등 9개)가 붙은 곡은 오디오를 보지 않고 바로 제외한다.
2. **오디오 판정**: 나머지 곡은 처음부터 끝까지 10초 창으로 나눈다. 곡 끝에 10초가 안 되는 부분이 남으면 끝에 맞춘 창을 하나 더 넣는다. 창마다 다음 점수를 계산한다.
   `보컬 점수 = cos(오디오, "vocals, singing voice") − cos(오디오, "instrumental background music")`
3. **곡 판정**: 점수가 임계값 `0.0554`를 넘는 창이 **하나라도** 있으면 보컬 곡으로 본다(`--agg max`).

임계값과 집계 방식은 실험 노트북 7장의 결론이다. MUSDB18 정답 데이터에서 Youden 기준으로 정했다.

## 2. 설계 문서 대비 점검

| 설계 문서 요구사항 | 이 스크립트 | 비고 |
|---|---|---|
| 보컬 태그 곡 우선 제외 | ✅ `VOCAL_TAGS` | `filter_reason='metadata'` |
| 사전학습 Voice/Instrumental 분류기 | ✅ (모델은 변경) | 후보였던 Essentia 대신 MuQ-MuLan 텍스트 점수를 쓴다. 실험에서 정답 데이터 AUC가 Essentia 0.831, MuQ 0.998이었다. 검색용 임베딩과 같은 모델이라 한 번의 추론으로 둘 다 얻는다. |
| 곡 **전체**를 분석 | ✅ | 앞부분만 보지 않는다. 끝 자투리도 창 하나로 덮는다. |
| 평균 대신 최댓값/연속 검출 시간 | ✅ `--agg max` (기본), `--agg run --min-run-sec 20` | 두 값 모두 `tracks.parquet`에 저장한다. |
| Instrumental Precision 우선 | ✅ | max 집계는 보컬이 잠깐만 나와도 제외한다(보수적). MUSDB test에서 Instrumental 정밀도 1.000. |
| 점수를 확률로 단정하지 않음 | ✅ | 점수는 두 문장과의 유사도 차이일 뿐이다. 판정은 임계값으로만 한다. |
| 연속 점수 저장, 임계값 변경 시 재추론 최소화 | ✅ | `vocal_scores/{track_id}.npz`(창 시각·점수·임베딩)와 `--rejudge` |
| Track/Segment Manifest 분리, `track_id`로 연결, Parquet | ✅ | |
| Instrumental 곡만 구간 정의, 10초·stride 10초 | ✅ | 끝의 10초 미만은 버린다. |
| 분할 오디오를 따로 저장하지 않음 | ✅ | 구간은 시각만 기록한다. |
| 저장 구조 `data/raw/audio`, `data/manifests`, `data/embeddings` | ✅ | 기본 경로가 이 구조다. |

**한계**: Jamendo 곡에는 사람이 확인한 정답이 없다. 실제 Jamendo 곡에서의 정확도는 보컬 태그 곡(대리 정답)으로만 확인했다. 노트북 60곡 실험에서는 60곡 중 35곡이 제외됐다. 처음엔 제외가 많은 쪽으로 기우는 설정이다. 결과가 너무 빡빡하면 `--rejudge`로 임계값만 올려 다시 판정한다(아래 5장).

## 3. 준비

```bash
pip install -r requirements.txt        # muq, pandas, pyarrow, static-ffmpeg, torch 등
```

데이터는 레포에 올리지 않는다(`.gitignore`의 `data/`). 각자 아래 위치에 둔다.

```text
data/
├── meta/raw_30s_cleantags.tsv     # MTG-Jamendo 메타데이터
└── raw/audio/00/1100.mp3 ...      # raw_30s tar(00.tar, 01.tar …)를 푼 폴더
```

다른 위치에 있으면 `--tsv`, `--audio-root`로 지정한다. 오디오 파일이 없는 곡(아직 내려받지 않은 폴더)은 자동으로 건너뛰고, 건너뛴 곡 수를 출력한다.

## 4. 실행

레포 루트에서 실행한다.

```bash
# 1) 5곡으로 시험 (MuQ 모델 첫 다운로드 포함)
python preprocessing/build_manifest.py --prefix 00/ --limit 5

# 2) 내려받은 곡 전체 처리. 중단돼도 다시 실행하면 점수가 있는 곡은 건너뛰고 이어서 한다
python preprocessing/build_manifest.py
```

- **소요 시간**: 노트북 측정에서 M1(8GB, MPS) 기준 MuQ 추론 시간은 곡 길이의 약 15%였다(RTF 0.154). 00/ 폴더(586곡, 37.8시간)라면 태그 제외 곡을 빼고 대략 5~6시간이다. CUDA GPU에서는 훨씬 빠르다.
- **`--prefix`는 처리 범위만 줄이는 옵션이다.** Manifest는 실행할 때마다 *그 실행의 대상 곡*으로 새로 쓴다. 00/, 01/을 `--prefix`로 따로 돌렸다면 마지막에 `--prefix` 없이 한 번 더 실행해야 Manifest에 전체 곡이 들어간다. 이때 점수는 이미 있으므로 추론하지 않는다.

## 5. 임계값·집계 방식 바꾸기 (재추론 없음)

```bash
python preprocessing/build_manifest.py --rejudge --threshold 0.08        # 덜 엄격하게
python preprocessing/build_manifest.py --rejudge --agg run --min-run-sec 20   # 20초 이상 연속일 때만 보컬
```

`tracks.parquet`의 `vocal_score_max`, `vocal_run_max_sec`를 보면 임계값을 바꿨을 때 몇 곡이 바뀔지 미리 셀 수 있다. 사용한 설정은 `threshold`, `agg` 열에 남는다.

## 6. 출력

### `data/manifests/tracks.parquet` — 곡 단위 (처리한 모든 곡)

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

디코딩에 실패한 곡은 경고만 출력하고 Manifest에서 빠진다.

### `data/manifests/segments.parquet` — Instrumental 곡의 10초 구간

| 열 | 설명 |
|---|---|
| `segment_id` | `{track_id}_{start_sec/10을 4자리로}`. 예: `track_0004400_0002` = 20~30초 |
| `track_id` | `tracks.parquet` 참조 |
| `start_sec`, `end_sec` | 0–10, 10–20, …; 끝의 10초 미만은 없음 |

### `data/embeddings/muqmulan_10s.parquet` — 구간 임베딩

`segment_id`, `track_id`, `embedding`(512차원, L2 정규화)이다. 보컬 검출에 쓴 MuQ-MuLan 임베딩을 그대로 저장한 것이라, 검색 단계에서 바로 쓸 수 있다. 행 순서와 `segment_id`는 `segments.parquet`와 같다.

### `data/vocal_scores/{track_id}.npz` — 재판정용 캐시

`starts`(창 시작 초), `scores`, `emb`, `duration`이다. 끝에 맞춘 검출 전용 창도 들어 있다. 지우면 다음 실행 때 그 곡을 다시 추론한다.

## 7. 10초 분할 코드와 합칠 때

이 스크립트는 **곡을 고르는 단계**(Track Manifest)를 맡는다. 구간·임베딩은 덤으로 같이 만든다. 분할 코드와는 아래 약속만 지키면 그대로 이어진다.

1. **입력은 `tracks.parquet`의 `is_instrumental == True` 곡만.** 분할 코드에서 보컬 판정을 다시 하지 않는다.
   ```python
   tracks = pd.read_parquet('data/manifests/tracks.parquet')
   tracks = tracks[tracks.is_instrumental]
   ```
2. **구간 규칙과 ID를 맞춘다.** 0초부터 10초 길이·stride 10초로 자르고, 끝의 10초 미만은 버린다. `segment_id = f'{track_id}_{int(start_sec // 10):04d}'`로 만든다. 이 규칙이면 분할 코드가 만든 구간과 `muqmulan_10s.parquet`가 `segment_id`로 바로 맞물린다.
3. **`segments.parquet`를 쓰는 주체를 하나로 정한다.** 두 코드가 같은 파일을 덮어쓰지 않게 한다. 다음 중 하나를 고른다.
   - (a) 분할 코드가 이 스크립트의 `segments.parquet`와 임베딩을 그대로 읽어 쓴다. 추론을 다시 하지 않아도 된다.
   - (b) 분할 코드가 `segments.parquet`를 직접 만든다. 그러면 이 스크립트의 구간 출력은 참고용으로만 쓴다.
4. **구간 길이나 stride를 바꾸면** 이 스크립트의 임베딩은 쓸 수 없다. 10초·stride 10초 전용이다. 분할 코드에서 임베딩을 새로 계산해야 하고, ID 규칙도 바꿔야 한다. 예를 들어 stride 5초면 `start_sec/10`이 정수가 아니므로 `{track_id}_{시작 ms}` 같은 규칙이 필요하다. 보컬 판정(`tracks.parquet`)은 구간 설정과 무관하므로 그대로 쓴다.
5. **임베딩을 새로 계산한다면 조건을 맞춘다.** 24kHz mono, `OpenMuQ/MuQ-MuLan-large`, 정확히 10초 입력을 쓴다. 10초 입력에서는 `model(wavs=x)`와 이 스크립트의 `get_audio_latents(x)`가 같은 값이다. 이 스크립트는 ffmpeg로 디코딩한다. librosa 등 다른 리샘플러를 쓰면 값이 미세하게 다를 수 있으니, 한 인덱스 안에서는 한 방식으로 통일한다.
6. **원곡 재생**은 `segments.track_id` → `tracks.audio_path`로 찾는다.
