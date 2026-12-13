# 텍스트팀 환경 설정

## Python 패키지 설치

저장소 루트에서 아래 명령을 실행합니다.

```bash
uv sync --locked --python 3.12 --group text
```

`text` 그룹에는 GPT 호출용 `openai`, PDF 처리용 `pypdf`, 환경 파일을 읽는 `python-dotenv`와 공통 MuQ-MuLan 환경이 포함됩니다. Parquet를 읽는 `pyarrow`는 공통으로 설치됩니다. VS Code에서 로컬 노트북을 쓰면 설치 명령에 `--group notebook`을 추가하고 프로젝트의 `.venv`를 커널로 선택합니다.

## OpenAI API 키

로컬 `.env`가 없으면 [환경 변수 예시](../.env.example)를 복사해 만듭니다.

```bash
cp .env.example .env
```

`.env`의 `OPENAI_API_KEY`에 발급받은 키를 넣습니다. `uv run`에 `--env-file .env`를 붙이면 Python 프로세스에 키가 전달되고, 코드의 `OpenAI()`가 해당 환경 변수를 읽습니다.

```bash
uv run --locked --python 3.12 --group text --env-file .env python "<실험 스크립트 경로>"
```

실험 코드가 시작할 때 `python-dotenv`의 `load_dotenv()`를 호출하는 방식도 사용할 수 있습니다. 실제 키는 `.env`에 보관하고, 노트북·코드·실험 결과에는 넣지 않습니다.

실험 기록 위치와 작성 항목은 [텍스트팀 실험 안내](../experiments/text/README.md)를 참고하세요.
