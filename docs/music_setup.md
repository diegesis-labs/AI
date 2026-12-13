# 음악팀 환경과 데이터 준비

## 로컬 실행 환경

저장소 루트에서 Python 3.12와 음악팀 의존성을 설치합니다.

```bash
uv sync --locked --python 3.12 --group music
```

VS Code에서 로컬 `.venv`를 노트북 커널로 쓰려면 아래 명령으로 설치하고, 커널 선택 창에서 프로젝트의 `.venv`를 선택합니다.

```bash
uv sync --locked --python 3.12 --group music --group notebook
```

음악팀 환경에는 구간 분할용 All-In-One 포크와 임베딩용 MuQ-MuLan이 포함됩니다. All-In-One이 MP3를 읽으려면 시스템의 `ffmpeg`, `ffprobe`가 필요합니다. macOS에서는 `brew install ffmpeg`로 설치하고 `ffprobe -version`으로 확인합니다.

## VS Code에서 Colab Latest T4 사용

1. VS Code에서 노트북을 열고 Colab Latest T4 커널에 연결합니다.
2. VS Code Explorer에서 저장소 루트의 `pyproject.toml`과 `uv.lock`을 선택합니다. 우클릭해 **Upload to Colab**을 누르고 현재 노트북에 연결된 서버의 `/content`에 올립니다. [Colab VS Code 공식 가이드](https://github.com/googlecolab/colab-vscode/wiki/User-Guide#uploading-files-to-colab-servers)
3. 런타임에서 `uv`를 찾을 수 없으면 노트북의 Python 셀에서 `%pip install uv`로 설치합니다. 아래 명령은 새 코드 셀에서 실행합니다.

```bash
%%bash
set -e
cd /content
nvidia-smi -L
uv sync --locked --python 3.12 --group music
```

동기화하면 Colab 런타임에 `/content/.venv`가 만들어집니다. 같은 런타임에서는 이 환경을 재사용하고, 새 런타임에 연결하면 파일 업로드와 설치를 진행합니다.

Colab 기본 Python과 프로젝트 Python의 버전은 다를 수 있습니다. 잠금 파일로 설치한 Python에서 GPU와 모델 패키지를 확인하려면 아래 셀을 실행합니다.

```bash
%%bash
set -e
MPLBACKEND=Agg /content/.venv/bin/python - <<'PY'
import sys

import torch
import transformers
from allin1_infer import analyze
from muq import MuQMuLan

assert torch.cuda.is_available()
print("Python:", sys.version.split()[0])
print("GPU:", torch.cuda.get_device_name(0))
print("Transformers:", transformers.__version__)
print("GPU 계산:", (torch.ones(3, device="cuda") * 2).tolist())
PY
```

모델 실행 셀에서도 `/content/.venv/bin/python`을 사용합니다. `MPLBACKEND=Agg`는 이 프로세스에서 Matplotlib이 화면 없이 실행되도록 설정합니다.

### 최종 잠금 파일 검증 결과

- Python `3.12.3`과 Tesla T4에서 음악팀 그룹을 설치했습니다. All-In-One 포크 `3.1.0`(커밋 `c83bc008`), MuQ `0.1.0`, Transformers `4.57.6` 조합으로 실행했습니다.
- 32초 합성음에서 All-In-One `harmonix-fold0`이 구간 2개를 반환했습니다. 구간에서 최대 10초를 잘라 24 kHz로 변환한 뒤 MuQ-MuLan 음원 임베딩 `(1, 512)`와 보컬·연주곡 유사도를 계산했습니다. 유사도 두 값이 모두 유한함을 확인했습니다.
- 실험 기록은 [음악팀 실험 안내](../experiments/music/README.md)에 따라 `experiments/music/<이슈번호>_<실험명>/`에 정리합니다.

## 로컬 데이터 구조

필요한 폴더는 데이터를 준비하거나 파이프라인을 실행할 때 만듭니다. 로컬과 Colab에서 저장소 루트 기준으로 같은 경로를 사용합니다.

```text
data/
├── .gitkeep            # GitHub에서 data/를 표시하는 파일
├── downloads/          # Drive에서 받은 압축 파일
├── raw/
│   └── audio/          # 압축을 푼 원본 음원
├── meta/               # MTG 후보 목록, 곡 정보, 라이선스와 출처
├── manifests/          # 보컬 판정과 구간 분할 중간 결과
├── embeddings/         # 내부 검증·후처리에 쓰는 임베딩 Parquet
└── delivery/
    ├── audio/          # R2에 올릴 음원 파일
    └── bundles/        # BE 적재용 ZIP
```

`data/.gitkeep`만 Git으로 추적합니다. 음원, 압축 파일, 메타데이터, 중간 결과와 전달 산출물은 `data/` 아래에 두고 팀 공유 저장소를 통해 관리합니다.

## BE 전달 경로와 묶음 규격

음악 묶음은 `data/delivery/bundles/`에 저장합니다. ZIP 최상위에는 `manifest.json`, `tracks.jsonl`, `segments.jsonl`, `segment_embeddings.muq-mulan.parquet`를 둡니다. `manifest.json`에도 폴더 경로 없이 파일 이름만 적습니다.

`data/delivery/audio/`에 준비한 음원은 R2의 `audio/` 아래에 먼저 업로드합니다. `tracks.jsonl`의 `audio_file`에는 업로드한 음원의 파일 이름을 적습니다. 필드와 형식은 [BE 산출물 묶음 규격](https://github.com/diegesis-labs/BE/blob/main/docs/AI_CONTRACT.md)을 따릅니다.

Spotify 또는 R2 접근이 필요한 실험은 [환경 변수 예시](../.env.example)를 참고해 로컬 `.env`를 설정합니다.
