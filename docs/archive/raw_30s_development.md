# 음악 구간 분할 및 임베딩 파이프라인 설계

> 보관 문서: raw_30s 기반 초기 개발 기록이다. 현재 기준은
> [MVP 설계](../segment_embedding_pipeline.md)와 [AI_CONTRACT](../AI_CONTRACT.md)를 따른다.

## 1. 목적

MTG-Jamendo 음원을 음악적으로 의미 있는 구간으로 나누고, 각 구간을
MuQ-MuLan의 음악-텍스트 공통 공간에 표현하는 대표 임베딩을 생성한다.
결과는 이후 소설 구간과 음악을 매칭하는 추천 파이프라인의 입력으로 사용한다.

이 문서는 MVP를 위한 첫 구현 범위와 현재 합의된 설계를 기록한다. 실제 데이터와
실행 결과에서 문제가 확인되면 근거를 남기고 별도 변경으로 개선한다.

## 2. 참고 자료

- 구조 분석 논문: [All-In-One Metrical And Functional Structure Analysis With Neighborhood Attentions on Demixed Audio](https://arxiv.org/abs/2307.16425)
- 원본 구현: [mir-aidj/all-in-one](https://github.com/mir-aidj/all-in-one)
- 추론 호환 구현: [openmirlab/all-in-one-infer](https://github.com/openmirlab/all-in-one-infer)
- MuQ 공식 구현: [tencent-ailab/MuQ](https://github.com/tencent-ailab/MuQ)
- MuQ-MuLan 모델: [OpenMuQ/MuQ-MuLan-large](https://huggingface.co/OpenMuQ/MuQ-MuLan-large)

## 3. 개발 데이터 범위

첫 구현에서는 MTG-Jamendo `raw_30s` 데이터 중 경로가 `00/`으로 시작하는
586곡을 사용한다.

- 배포 이름과 달리 `00/` 아카이브의 MP3는 30초 발췌본이 아니라 전체 곡이다.
- 이번 개발 단계에서는 보컬 필터링을 적용하지 않는다.
- 최종 파이프라인에서는 보컬이 없는 곡만 입력받을 예정이다.
- 데이터 범위는 YAML 설정으로 바꿀 수 있어야 한다.
- 메타데이터 파일은 `raw_30s.tsv`이며 전체 55,701행 중 `00/` 586행을 선택한다.
- 고정 열은 `TRACK_ID`, `ARTIST_ID`, `ALBUM_ID`, `PATH`, `DURATION`, `TAGS`다.
  태그가 여러 개인 행은 여섯 번째 열 이후에도 탭 구분 태그가 이어지므로 모두 보존한다.
- 586곡의 실제 길이는 약 30.0~1,723.6초이고 중앙값은 약 211.0초다.
- TSV의 `DURATION`과 오디오 헤더 길이의 차이는 최대 약 0.10초였다. 두 값은
  각각 `catalog_duration_sec`, `audio_duration_sec`으로 보존한다.

실제 데이터와 생성물은 모두 저장소의 `data/` 아래에 두며 Git에는 포함하지 않는다.

공식 `raw_30s_audio-00.tar` 검증 결과는 다음과 같다.

- 아카이브 SHA-256:
  `c569f4b7264995c06de93eb6c20138d9355274508dde37085ed992fc990d930b`
- 아카이브 내부 MP3: 586개
- 공식 트랙별 SHA-256 대조: 586/586 통과

```text
data/
├── downloads/                    # 검증 전 원본 배포 아카이브
├── meta/                         # MTG 메타데이터와 공식 checksum
├── raw/audio/00/                 # 개발용 원본 음원
├── models/                       # 프로젝트 로컬 모델 캐시
├── work/allinone/                # All-In-One 임시 작업 경로
├── cache/allinone/               # 트랙별 All-In-One 재시작 캐시
├── cache/embeddings/             # 트랙별 임베딩 재시작 캐시
├── manifests/segments.parquet    # 최종 구간 manifest
└── embeddings/
    └── segment_embeddings.parquet
```

## 4. 전체 처리 흐름

```text
MTG 메타데이터와 원본 음원
    → path_prefix="00/" 대상 선택
    → All-In-One 기능적 구조 분석
    → 구간 경계 및 기능 레이블 검증
    → segments.parquet
    → 원본 음원에서 구간 파형을 메모리로 읽기
    → MuQ-MuLan model-native 추론
    → 구간 평균 벡터 최종 L2 정규화
    → segment_embeddings.parquet
```

오디오 구간 파일은 만들지 않는다. 원본 음원 경로와 구간의 시작·종료 시각을
manifest에 기록하고, 추론할 때 필요한 구간만 메모리에서 읽는다.

## 5. All-In-One 구조 분석

### 5.1 구현체

초기 모델은 `harmonix-all`을 사용한다. 이는 Harmonix Set의 8개 fold 모델 출력을
평균하는 All-In-One의 기본 앙상블 모델이다.

원본 `allin1` PyPI 패키지는 현재 Python 3.12와 최신 NATTEN 조합에서 설치 및 API
호환 문제가 보고되어 있다. 이 프로젝트는 추론 전용 호환 구현인
`all-in-one-infer`를 사용한다.

호환 구현은 다음 조건으로 사용한다.

- 원 저자의 `harmonix-all` 체크포인트와 결과 구조를 사용한다.
- 정확한 Git commit을 의존성 잠금 파일과 실행 메타데이터에 기록한다.
- 공개 추론 API만 어댑터 뒤에서 사용한다.
- 구현체를 교체해도 나머지 파이프라인이 바뀌지 않도록 경계를 분리한다.
- 소량의 실제 음원으로 출력 구조와 구간 결과를 검증한다.

현재 의존성은 `openmirlab/all-in-one-infer`의
`c83bc00800fe5e6edf568ace427fd35587d7d567` commit에 고정한다. Python 3.12에서
설치와 import를 확인했다. 이 구현의 All-In-One과 Demucs 실행 장치는 CPU 또는
CUDA이며 MPS는 사용하지 않는다.

### 5.2 구간 레이블

Harmonix 모델의 레이블은 다음과 같다.

```text
start, end, intro, outro, break, bridge, inst, solo, verse, chorus
```

`start`와 `end`도 시작·종료 시각을 가진 구간으로 출력된다. 첫 구현에서는 특별
취급하지 않고 다른 유효 구간과 동일하게 manifest와 임베딩 대상에 포함한다.

### 5.3 경계 처리

모델이 예측한 구간의 의미는 바꾸지 않는다. 다만 실제 5곡 검증에서 All-In-One의
10ms 단위 종료 경계가 파일 끝보다 3.3~6.7ms 길게 반올림되는 사례가 확인되어,
재생 및 디코딩 가능한 마지막 지점을 다음 규칙으로 보정한다.

- 마지막 구간의 종료 경계만 대상이다.
- 실제 음원 끝을 초과한 값이 0초보다 크고 10ms 이하일 때만 음원 끝으로 clamp한다.
- 모델 원본 값은 `raw_end_sec`에 보존한다.
- `boundary_adjustment`에 `clamp_end_to_audio_duration`을 기록한다.
- 10ms보다 큰 초과는 수정하지 않고 invalid로 기록한다.

그 밖의 경계는 유효성만 검사한다.

- 구간 시작과 종료가 음원 범위 안에 있는지 확인한다.
- 구간 길이가 양수인지 확인한다.
- 구간 순서와 겹침·공백 여부를 확인한다.
- 원본 경계와 실제 사용 경계를 모두 기록한다.
- 오류나 경고를 조용히 수정하지 않고 상태와 원인을 남긴다.

다음 처리는 하지 않는다.

- 같은 레이블의 인접 구간 병합
- 짧은 구간을 이웃 구간과 병합
- 가장 가까운 beat 또는 downbeat로 경계 이동
- 임의의 최소 구간 길이 적용
- 잘못된 구간의 묵시적 삭제

구간 분할 결과는 MVP에서 실제 재생 위치로도 사용한다. 재생 품질 문제가 확인되면
후속 실험에서 경계 보정이나 최소 재생 길이를 검토한다.

## 6. MuQ-MuLan 구간 임베딩

### 6.1 모델

```yaml
package: muq==0.1.0
transformers: 4.47.1
model_id: OpenMuQ/MuQ-MuLan-large
model_revision: 2e01c796b71dca71b45251384c04cd7b237c9020
sample_rate: 24000
dtype: float32
embedding_dim: 512
```

`muq==0.1.0`은 `transformers` 버전 범위를 제한하지 않는다. 2026-12-05 기준
최신 5.26.0에서는 Conformer 설정 API가 호환되지 않았으므로, MuQ 0.1.0 배포
시점의 안정판인 4.47.1로 고정한다.

모델 가중치는 CC BY-NC 4.0이다. 현재 프로젝트는 상업화를 계획하지 않은 개발 및
연구 단계에서 사용한다.

### 6.2 창 처리

구간마다 10초 스니펫 파일을 직접 생성하지 않는다. 구간 파형 전체를 MuQ-MuLan의
공개 인터페이스에 전달하고 모델의 기본 처리를 사용한다.

```yaml
windowing: model_native
short_segment_policy: skip_below_minimum
minimum_segment_duration_sec: 0.05
overlap: false
```

공식 구현은 10초 비중첩 창의 임베딩을 구한 뒤 평균한다. 10초보다 짧은 구간과
마지막 잔여 오디오도 모델 기본 동작에 맡긴다. 실제 결과에서 문제가 확인되기
전까지 별도 패딩, 문맥 확장, 중첩 창을 추가하지 않는다.

실제 5곡 검증에서는 20ms `start`와 6.7ms `end` 구간이 MuQ 내부 STFT의 최소
입력보다 짧아 실패했다. 수 ms 오디오를 반복해 인위적인 임베딩을 만들지 않도록
50ms 미만 구간은 모델에 전달하지 않고 `skipped_too_short`로 기록한다. manifest와
원본 경계는 유지하며 임베딩 값은 null로 둔다.

### 6.3 정규화

MuQ-MuLan은 각 내부 창의 임베딩을 L2 정규화한 뒤 구간 단위로 평균한다. 검색에서
일관된 코사인 유사도를 사용하기 위해 평균 결과를 한 번 더 L2 정규화한다.

```text
창별 모델 임베딩
    → 구간 내부 평균
    → 평균 벡터의 L2 norm 기록
    → 평균 벡터 최종 L2 정규화
```

최종 결과에는 다음을 함께 저장한다.

- `embedding`: L2 정규화된 512차원 `float32` 벡터
- `embedding_norm_before_l2`: 최종 정규화 전 평균 벡터의 norm
- `embedding_normalization`: 적용한 정규화 방식

## 7. 출력

CSV 대신 Parquet을 사용한다. 임베딩은
`fixed_size_list<float32>[512]`로 저장한다. 자료형과 nullable 여부의 기준 정의는
[`schemas.py`](../src/diegesis_ai/music/schemas.py)에 둔다.

### 7.1 `segments.parquet`

한 행은 한 구간을 나타낸다. 최소한 다음 정보를 포함한다.

- 실행, 트랙, 구간 식별자와 곡 내부 순서
- 원본 음원 상대 경로와 실제 길이
- 원본 및 실제 사용 시작·종료 시각
- 기능 레이블과 구간 길이
- 경계 검증 상태와 메시지
- BPM, beat, downbeat 등 보존 가능한 구조 정보
- All-In-One 모델, 구현체, revision과 실행 장치

### 7.2 `segment_embeddings.parquet`

한 행은 한 구간의 대표 임베딩을 나타낸다. 최소한 다음 정보를 포함한다.

- `track_id`, `segment_id`
- 실제 임베딩에 사용한 구간 시작·종료 시각
- 512차원 임베딩과 정규화 전 norm
- 모델 ID, 모델 revision, 패키지 버전
- 샘플링 레이트, dtype, 내부 창 정책과 창 수
- 실제 실행 장치
- 추론 성공 여부와 오류 메시지
- 설정 hash와 코드 Git commit

실패하거나 유효하지 않은 구간도 행을 남기되 `embedding`은 null로 두고
`inference_status`와 `error_message`에 원인을 기록한다.

## 8. 재시작과 캐시

전체 실행이 중단되어도 완료한 트랙을 다시 추론하지 않도록 트랙 단위로 캐시한다.

```text
data/cache/allinone/<track_id>.json
data/cache/embeddings/<track_id>.parquet
```

- All-In-One 원본 결과는 공식 출력과 같은 JSON으로 보존한다.
- 임베딩 중간 결과는 트랙별 Parquet으로 보존한다.
- 정상 완료된 캐시는 기본적으로 재사용한다.
- 캐시에는 입력 파일 크기·수정 시각, 모델, 구현 revision, 장치와 구간 경계를
  기록한다. 현재 입력이나 설정과 다르면 재사용하지 않고 명시적으로 중단한다.
- 덮어쓰기는 명시적인 설정이 있을 때만 허용한다.
- 임시 파일에 먼저 기록하고 성공한 뒤 최종 파일로 교체한다.
- 전체 처리가 끝나면 트랙별 결과를 최종 Parquet으로 병합한다.

## 9. 실행 환경

- Python 소스 코드로 구현한다.
- Python 3.12와 `uv`로 환경 및 잠금 파일을 관리한다.
- 저장소가 iCloud Drive 아래에 있으므로 가상환경 실체는 동기화 제외 이름인
  `.venv.nosync`에 두고 `.venv` 심볼릭 링크로 접근한다. 패키지 파일의 iCloud
  충돌 사본 생성을 방지하기 위한 로컬 실행 환경 규칙이다.
- 루트에서 하나의 main entry point로 실행한다.
- 데이터, 모델, 장치, 출력 경로는 YAML로 설정한다.
- 자동 장치 fallback은 사용하지 않고 실제 실행 장치를 기록한다.

All-In-One 호환 구현은 CPU와 CUDA를 사용하며 MPS를 지원하지 않는다. MuQ-MuLan은
로컬 MPS를 우선 검증한다.

실행 환경은 다음 순서로 결정한다.

1. 로컬 CPU에서 1곡 end-to-end smoke test를 수행한다.
2. 5~10곡으로 처리 시간을 측정한다.
3. 예상 전체 시간이 감당 가능하면 로컬 CPU로 실행한다.
4. 너무 오래 걸리면 Colab CUDA에서 같은 Python main을 실행한다.

Colab을 사용하더라도 파이프라인 로직은 노트북에 작성하지 않는다. 노트북은 환경
설치, 데이터 경로 연결, main 실행과 결과 저장만 담당한다.

### 9.1 실행 명령

```bash
uv sync --locked

# All-In-One만 1곡 검증
uv run python main.py --stage segment --limit 1

# 기존 segments.parquet을 이용해 MuQ-MuLan만 1곡 검증
uv run python main.py --stage embed --limit 1

# 설정에 선택된 전체 범위를 순서대로 실행
uv run python main.py --stage all
```

특정 곡은 `--track-id track_0001100`처럼 선택한다. 기본 설정은 기존 정상 캐시를
재사용한다. 의도적으로 다시 계산할 때만 YAML의 `output.overwrite`를 `true`로 바꾼다.

### 9.2 로컬 실측 결과

2026-12-05 Apple Silicon 노트북에서 개발 범위의 첫 5곡을 측정했다.

- All-In-One CPU: 기존 1곡 캐시 + 새 4곡 처리에 167.5초
- 새 곡 기준 평균: 약 41.9초/곡
- 586곡 전체 CPU 예상: 약 6.8시간
- MuQ-MuLan MPS: 5곡 70구간 처리에 25.1초
- MuQ 결과: 68구간 성공, 50ms 미만 2구간 `skipped_too_short`, 실제 오류 0개
- 임베딩 캐시 재실행: 5곡 0.95초

같은 환경에서 범위를 50곡으로 확장한 결과는 다음과 같다.

- 기존 5곡 캐시 + 새 45곡 end-to-end 실행: 2,282초(약 38분 2초)
- 구조 구간: 643개, invalid 0개
- 10ms 이하 마지막 경계 보정: 38개
- 임베딩: 619개 성공, 50ms 미만 24개 `skipped_too_short`, 실제 오류 0개
- 성공 임베딩 norm 범위: 약 0.99999994~1.00000007
- 50곡 전체 캐시 재실행: 1.17초
- 남은 536곡의 로컬 예상 시간: 약 7.5시간

MuQ-MuLan은 MPS에서 정상 동작했다. 전체 처리 시간의 병목은 CPU All-In-One과
Demucs이므로, 전체 586곡 실행은 로컬 장시간 실행과 Colab CUDA 중에서 선택한다.

## 10. 검증 기준

- 동일한 설정은 같은 입력 범위를 선택해야 한다.
- 모든 `segment_id`는 실행 내에서 고유해야 한다.
- 모든 임베딩은 `segment_id`로 구간 manifest와 연결되어야 한다.
- 원본 경계와 검증 결과를 추적할 수 있어야 한다.
- 성공한 임베딩은 512차원 `float32`이며 norm이 허용 오차 내에서 1이어야 한다.
- 모델, revision, 설정, 코드 commit과 실행 장치를 확인할 수 있어야 한다.
- 실패한 트랙과 구간의 원인을 확인할 수 있어야 한다.
- 재실행 시 정상 완료한 트랙을 건너뛸 수 있어야 한다.
- 오디오 구간 파일이 생성되지 않아야 한다.

## 11. 이번 범위에서 제외하는 항목

- 보컬 여부 판정 및 instrumental 필터링
- `01/` 이후 MTG 데이터 처리
- All-In-One 경계 품질의 정량 평가
- 동일 레이블 구간 병합
- 짧은 구간의 병합, 패딩, 문맥 확장 비교
- 오버랩 창 비교
- 텍스트 또는 소설 임베딩
- 음악과 소설 간 유사도 및 최종 추천 로직
- 서비스 API와 배포
- 상업용 모델 라이선스 검토

## 12. 실제 실행 후 확정할 사항

- 실제 구간 길이 분포와 10초 미만 구간 비율
- 로컬 CPU 실측 속도와 Colab CUDA 사용 여부
- MuQ-MuLan 전체 모델의 MPS 연산 호환성과 메모리 사용량
