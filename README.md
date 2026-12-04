# AI

분위기에 맞는 노래를 재생해 주는 E-Book 플랫폼의 AI 레포입니다. 음원 전처리, 임베딩, 소설 장면과 음악의 매칭 실험을 다룹니다.

## 음악 구간 임베딩 파이프라인

설계와 실행 방법은 [음악 구간 분할 및 임베딩 파이프라인 문서](docs/segment_embedding_pipeline.md)를 참고합니다.

```bash
uv sync --locked
uv run python main.py --stage segment --limit 1
uv run python main.py --stage embed --limit 1
```

모델, 장치, 입력 범위와 출력 경로는 `configs/segment_embedding.yaml`에서 관리합니다.
실제 음원, 모델 가중치, 캐시와 Parquet 결과는 `data/` 아래에 생성되며 Git에 포함되지 않습니다.
