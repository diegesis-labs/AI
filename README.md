# AI

분위기에 맞는 노래를 재생해 주는 E-Book 플랫폼의 AI 레포입니다. 음원 전처리, 임베딩, 소설 장면과 음악의 매칭 실험을 다룹니다.

## 음악 구간 임베딩 파이프라인

설계와 실행 방법은 [음악 구간 분할 및 임베딩 파이프라인 문서](docs/segment_embedding_pipeline.md)를 참고합니다.

### 실행 환경 준비

이 프로젝트는 Python 3.12와 `uv`를 사용합니다. macOS의 기본 `python3` 대신 항상
`uv run python`으로 실행합니다.

```bash
uv sync --locked
uv run python --version
uv run python -c "import torch; print(torch.backends.mps.is_available())"
```

Apple Silicon 환경에서는 마지막 명령이 `True`인지 확인합니다. 현재 기본 설정은 All-In-One
구조 분할은 CPU, MuQ-MuLan 임베딩은 MPS를 사용합니다.

### 50곡 실행

개발 범위인 `00/` 음원 중 앞의 50곡을 분할하고 임베딩하려면 다음 명령을 사용합니다.

```bash
uv run python main.py --stage all --limit 50
```

`all` 단계는 구조 분할과 임베딩을 순서대로 실행합니다. 기존 곡별 캐시가 있으면 재사용하므로
같은 설정으로 다시 실행할 때는 빠르게 완료됩니다.

단계별로 실행해야 할 경우에는 동일한 범위를 지정합니다.

```bash
uv run python main.py --stage segment --limit 50
uv run python main.py --stage embed --limit 50
```

임베딩 단계는 기존 `segments.parquet`을 입력으로 사용하므로, 일반적인 실행에는 범위 불일치를
피할 수 있는 `--stage all`을 권장합니다.

### 실행 결과

- 구간 매니페스트: `data/manifests/segments.parquet`
- 구간 임베딩: `data/embeddings/segment_embeddings.parquet`
- 곡별 All-In-One 캐시: `data/cache/allinone/`
- 곡별 임베딩 캐시: `data/cache/embeddings/`

`non_success`에는 실제 오류뿐 아니라 너무 짧아서 의도적으로 건너뛴 구간도 포함됩니다. 자세한
상태는 임베딩 Parquet의 `inference_status`와 `error_message` 컬럼으로 구분합니다.

### 실행 범위 변경

특정 곡 하나만 실행할 수 있습니다.

```bash
uv run python main.py --stage all --track-id track_0001100
```

`--limit`이나 `--track-id`를 변경하면 최종 통합 Parquet도 해당 범위의 결과로 교체됩니다. 곡별
캐시는 유지되므로 다시 `--limit 50`으로 실행하면 50곡 통합 결과를 복원할 수 있습니다.

`00/`의 586곡 전체를 처리하려면 `--limit`을 생략합니다. 장시간 실행 중 Mac의 자동 잠자기를
방지하려면 `caffeinate`를 함께 사용합니다.

```bash
caffeinate -i uv run python main.py --stage all
```

모델, 장치, 입력 범위와 출력 경로는 `configs/segment_embedding.yaml`에서 관리합니다.
실제 음원, 모델 가중치, 캐시와 Parquet 결과는 `data/` 아래에 생성되며 Git에 포함되지 않습니다.
