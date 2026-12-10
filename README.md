# AI

분위기에 맞는 노래를 재생하는 E-Book 플랫폼의 AI 저장소입니다. 음악팀은 음원 전처리, 구간 분할, 임베딩을 담당하고 텍스트팀은 소설 장면 분석과 음악 매칭 실험을 담당합니다.

## 시작하기

- [음악팀 환경 및 데이터 준비](docs/music_setup.md)
- [텍스트팀 환경 및 API 키 설정](docs/text_setup.md)
- [저장소 운영 및 main 보호](docs/repository_setup.md)
- [실험 기록·브랜치·커밋·PR 규칙](CONTRIBUTING.md)

## 폴더 구조

```text
AI/
├── README.md                          # 프로젝트 소개와 시작 가이드
├── CONTRIBUTING.md                    # 실험 기록·브랜치·커밋·Issue·PR 규칙
├── .env.example                       # R2·Spotify·OpenAI 환경 변수 예시
├── .gitignore                         # 로컬 데이터·비밀값·생성 파일 제외
├── pyproject.toml                     # Python 버전과 공통·팀별 의존성
├── uv.lock                            # 설치할 의존성 버전을 고정하는 잠금 파일
├── .github/
│   ├── pull_request_template.md       # 관련 Issue·작업 내용·체크리스트
│   └── workflows/
│       └── pr-check.yml               # 두 팀의 main 대상 PR에 적용되는 검사
├── docs/
│   ├── music_setup.md                 # 음악팀 환경과 로컬 데이터 경로
│   ├── text_setup.md                  # 텍스트팀 환경과 OpenAI API 키 설정
│   └── repository_setup.md            # 저장소 운영과 main 보호 설정
├── configs/                           # 공용 파이프라인 실행 설정
├── src/
│   └── diegesis_ai/
│       ├── music/                     # 재사용하는 음악팀 파이프라인 코드
│       └── text/                      # 재사용하는 텍스트팀 파이프라인 코드
├── experiments/
│   ├── music/                         # Issue별 음악 실험 노트북과 Markdown 기록
│   │   └── README.md                  # 음악 실험을 추가하는 방법
│   └── text/                          # Issue별 텍스트 실험 Markdown·스크립트
│       └── README.md                  # 텍스트 실험을 추가하는 방법
├── tests/                             # 파이프라인 검증 테스트
└── data/
    └── .gitkeep                       # GitHub에 data 폴더를 표시하는 파일
```

`configs/`, `src/diegesis_ai/`, `tests/`는 각 기능 PR에서 설정·코드·테스트를 추가할 경로입니다. 실제 데이터의 경로는 [음악팀 가이드](docs/music_setup.md#로컬-데이터-구조)에 정리합니다.
