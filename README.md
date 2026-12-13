# Diegesis AI

소설 장면에 어울리는 음악을 추천하기 위한 AI 파이프라인입니다. 음악팀 MVP는 MTG-Jamendo
moodtheme `00/` 중 외부 보컬 필터를 통과한 114곡을 구조 구간으로 나누고 MuQ-MuLan 임베딩을
생성합니다. 산출물 기준은 [AI_CONTRACT.md](docs/AI_CONTRACT.md)입니다.

`AI_CONTRACT.md`는 외부에서 가져온 계약 원문이며 이 저장소의 구현 작업으로 수정하지 않습니다.
프로젝트의 처리 정책·실행 결과는 내부 설계 및 검증 문서에 기록합니다.

## MVP v1 처리 완료 현황

무보컬 **114곡 전체의 구조 분석·임베딩·음악 묶음 생성과 로컬 검증을 완료**했습니다.
All-In-One 원본 구간 1,173개를 같은 라벨끼리 병합하여 549개로 만들었고,
50ms 미만 47개를 제외한 **502개 구간·512차원 벡터**를 최종 산출물에 담았습니다.
유효하지 않은 구간과 실제 추론 오류는 모두 0개입니다.

같은 114곡에서 병합으로 구간 수는 53.20% 줄었고, 평균 길이는 18.26초에서 39.01초로
늘었습니다. 짧은 구간 제외 후 최종 평균은 42.66초입니다. 길이 분포·라벨별 변화·용량·
실행시간의 집계 기준과 결과는 [처리·검증 기록](docs/music_mvp_v1_validation.md)에 정리했습니다.

현재 생성된 결과는 다음 위치에 있습니다. 이 경로는 완료된 실행의 기록이며 새 실행의 기본
출력 폴더를 뜻하지 않습니다.

```text
data/runs/moodtheme_00_mvp_v1/release/
├── bundle_001/segments.jsonl
├── bundle_001/segment_embeddings.muq-mulan.parquet
├── bundle_001/tracks.jsonl
├── bundle_001/manifest.json
├── music_bundle_001.zip
├── audio/                  # 114곡, 원본과 SHA-256 일치
├── audio_upload.jsonl
├── track_metadata.parquet
├── track_metadata.provenance.json
└── validation_report.json
```

ZIP은 1,507,659바이트로 한 묶음에 들어갑니다. 114곡의 제목·아티스트·라이선스·저작자 표기는
MTG 공식 추가 자료에서 모두 채웠습니다. 로컬 필수값 검증은 통과했으며,
**음원 업로드 미확인으로 백엔드 적재 준비 상태는 `false`**입니다.
검증 근거와 완료 범위는 [MVP v1 검증 기록](docs/music_mvp_v1_validation.md)에 있습니다.

## 준비

Python 3.12와 `uv`를 사용합니다. 저장소 루트에서 실행합니다.

```bash
uv sync --locked
uv run python -m diegesis_ai.music.prepare
uv run python -c "import torch; print(torch.backends.mps.is_available())"
```

`prepare`는 공식 moodtheme **audio-low 00** 약 517MB를 다운로드하고 아카이브와 202곡의
SHA-256을 검증합니다. raw_30s 파일로 대체하지 않습니다. 외부 판정 원본은 다음 위치에 둡니다.

공식 `raw.meta.tsv`와 `audio_licenses.txt`도 고정 커밋·SHA-256으로 확인한 뒤,
`data/meta/moodtheme_00_track_metadata.parquet`을 생성합니다. 필수값이 없으면 임의 값으로
대체하지 않고 중단합니다. 수집·연결·라이선스 변환 규칙은
[메타데이터 보완 기록](docs/music_metadata_enrichment.md)에 있습니다.

```text
data/inputs/vocal_filter/moodtheme_00/
├── VOCAL_FILTER_README.md
├── manifests/tracks.parquet
├── manifests/tracks.csv
└── vocal_scores/*.npz
```

선별 기준은 `tracks.parquet`의 `is_instrumental == true`입니다. 기존 보컬 점수의 창별
임베딩은 재사용하지 않고 새 음원에서 병합된 구조 구간별로 다시 계산합니다.
현재 기본 장치는 All-In-One CPU, MuQ-MuLan MPS이며 MPS 확인 결과가 `True`여야 합니다.

## 전체 실행

```bash
caffeinate -i uv run python -u main.py --stage all
```

114곡 전체를 처리합니다. `caffeinate`는 macOS 자동 잠자기를 방지합니다.
매번 `data/runs/<run_id>/`를 새로 만들기 때문에 이전 결과를 덮어쓰지 않습니다.
중단 후 같은 명령을 다시 실행하면 새 실행 폴더에서 완료된 곡별 캐시를 재사용합니다.
오류가 남은 임베딩 캐시는 해당 곡을 다시 계산합니다. 입력·설정이 달라진 캐시는 오류로 알립니다.

일부 곡만 처리해도 별도 실행 폴더가 만들어집니다.

```bash
uv run python main.py --stage all --limit 1
uv run python main.py --stage all --track-id track_0013400
```

`--limit`은 무보컬 곡을 MTG 메타데이터 순서로 선택한 뒤 적용합니다.
`--track-id`도 무보컬 선택 목록 안의 곡만 받습니다.

## 결과

```text
data/runs/<run_id>/
├── run.json                          # 설정·입력 해시·선택 목록·코드 버전
├── segments.internal.parquet         # 병합 구간·원본 인덱스·검증 정보
├── embeddings.internal.parquet       # 벡터·상태·모델·음원 해시
└── release/
    ├── bundle_001/
    │   ├── manifest.json
    │   ├── tracks.jsonl
    │   ├── segments.jsonl
    │   └── segment_embeddings.muq-mulan.parquet
    ├── music_bundle_001.zip
    ├── audio/<track_id>.mp3           # 재인코딩 없이 원본 audio-low 복사
    ├── audio_upload.jsonl            # 원본·업로드 키·checksum 대응표
    └── validation_report.json
```

같은 라벨이 경계 공백·중첩 없이 이어지면 하나로 합칩니다. 병합 후 50ms 미만 구간은
최종 구간·벡터에서 함께 제외합니다. 정상 구간마다 L2 정규화한 512차원 float32 벡터 하나를
담으며, 납품용 임베딩 Parquet은 `id`, `embedding` 두 열입니다.
ZIP은 30MB, 압축 전 합계는 100MB 이하로 제한하고, 넘으면 곡 단위로 묶음을 나눕니다.

**메타데이터 정책:** 태그용 TSV와 공식 추가 메타데이터·곡별 라이선스 자료를 ID로 연결합니다.
제목·아티스트·라이선스·저작자 표기는 빈 값과 잘못된 문자열을 거부합니다.
국가별 CC 라이선스는 규약의 SPDX 일반 식별자로 바꾸되 원래 URL과 국가 코드를 보존합니다.
보고서의 `bundle_schema_valid`·`track_metadata_complete`는 로컬 검증 결과이며,
`backend_ready`는 음원 업로드가 확인되지 않아 `false`입니다. 외부 저장소 업로드는 별도입니다.

## 단계별 실행

```bash
uv run python main.py --stage segment --run-dir data/runs/my_music_run
uv run python main.py --stage embed --run-dir data/runs/my_music_run
uv run python main.py --stage export --run-dir data/runs/my_music_run
```

`segment`에는 새 폴더를, `embed`·`export`에는 기존 폴더를 지정합니다. 부분 실행의
`--limit`·`--track-id`는 후속 단계에도 동일하게 지정합니다. 설정·선택·음원이 바뀌면
새 실행을 시작합니다. `release/`는 덮어쓰지 않습니다.

설정은 [YAML](configs/segment_embedding.yaml), 처리 정책은 [설계 문서](docs/segment_embedding_pipeline.md)에
있습니다. 이전 개발 데이터는 `data/archive/raw_30s_development/`, 개발 이력은
`docs/archive/raw_30s_development.md`에 보존합니다. 데이터·모델·결과는 Git에 포함하지 않습니다.

```bash
uv run pytest -q
uv run ruff check src tests
```
