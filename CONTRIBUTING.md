# AI팀 협업 규칙

이 문서는 [깃허브 1차 세팅 협의](https://raewoo0908.atlassian.net/wiki/spaces/Diegesis/pages/9207812/1)를 바탕으로 MUSIC·TEXT 팀이 같은 저장소에서 작업하는 절차를 정리합니다.

## 폴더와 실험 기록

| 경로 | 용도 |
| --- | --- |
| `experiments/music/<이슈번호>_<실험명>/` | 음악팀 노트북과 Markdown 실험 기록 |
| `experiments/text/<이슈번호>_<실험명>/` | 텍스트팀 Markdown 실험 기록과 재현용 코드 |
| `src/diegesis_ai/<팀>/` | 기능 PR에서 추가하는 재사용 파이프라인 코드 |
| `configs/` | 공용 실행 설정 |
| `tests/` | 파이프라인 검증 테스트 |
| `data/` | Git에서 제외하는 로컬 데이터와 산출물 |

- Issue별 폴더의 `README.md`에 실험 목적, 입력, 설정, 방법, 결과, 한계와 관련 Issue를 적습니다. 노트북이나 재현용 스크립트가 있으면 같은 폴더에 둡니다.
- 음악팀은 최종 노트북과 Markdown 요약을 함께 남깁니다. 텍스트팀은 Markdown에 모델 ID, 프롬프트, 입력과 평가 조건을 기록합니다.
- 원본 데이터·모델 가중치·대량 산출물은 팀 공유 저장소에서 관리합니다. 로컬 데이터 경로는 [음악팀 가이드](docs/music_setup.md#로컬-데이터-구조)를 참고합니다. 실제 API 키는 로컬 환경 파일에 보관합니다.

## 브랜치

새 작업은 최신 `main`에서 브랜치를 만들어 시작합니다. 기존 개인 브랜치는 보존하고, 합류 방법은 팀에서 검토합니다. 작업 브랜치로 푸시한 뒤 PR을 열어 `main`에 반영합니다. Markdown 보고서만 수정하는 작업도 같은 절차를 따릅니다.

| 종류 | 용도 | 예시 |
| --- | --- | --- |
| `exp/` | 모델·프롬프트·데이터 실험 | `exp/music/12-muq-comparison` |
| `feat/` | 기능 추가 | `feat/music/12-segment-export` |
| `fix/` | 오류 수정 | `fix/music/12-audio-path` |
| `docs/` | 보고서·문서 수정 | `docs/text/12-experiment-report` |
| `chore/` | 환경·공통 저장소 설정 | `chore/12-repository-setup` |

브랜치 하나에 하나의 작업 목적을 담고, 번호는 실제 Issue 번호를 사용합니다. `main`에는 검토가 끝난 최종 노트북, 보고서와 재현에 필요한 설정을 반영합니다. 임시 파일과 대용량 출력은 별도 보관합니다. 결과가 기대에 못 미친 실험도 결론과 한계가 정리되면 공유할 수 있습니다.

## 커밋

형식은 `종류(범위): 변경 내용`입니다. 범위는 `music`, `text`, `common`을 사용합니다.

- `feat(music): 태깅 비교 노트북 추가`
- `fix(music): 음원 경로 매칭 오류 수정`
- `docs(text): 프롬프트 비교 보고서 추가`
- `refactor(music): 구간 분할 함수 분리`
- `chore(common): 공통 실행 환경 파일 추가`

한 커밋에는 설명할 수 있는 하나의 변경을 담습니다. 변경 내용을 확인한 뒤 커밋하고 작업 브랜치에 푸시합니다.

## Issue, Projects, PR

1. 각 팀장이 목적, 할 일, 담당자와 완료 기준을 적어 Issue를 만들고 Projects에 연결합니다.
2. 해당 Issue의 작업 브랜치에서 변경한 후 `main`을 대상으로 PR을 엽니다.
3. PR에 관련 Issue, 작업 내용, 실험 결과와 검증 범위를 적습니다. 아직 확인하지 못한 항목도 남깁니다.
4. 작성자 외 최소 1명이 검토합니다. 팀 작업은 해당 팀장이 승인하며, 팀장이 작성한 공통 설정 PR은 상대 팀장이 검토합니다.
5. 완료 기준을 모두 충족하면 병합하고 Projects 상태를 갱신합니다. 일부만 완료했으면 남은 작업을 Issue에 기록합니다.

완료한 Issue는 PR 본문에 `Closes #12` 형태로 연결합니다. 진행 중인 Issue는 `Refs #12`처럼 참조합니다. 번호는 예시입니다.

## 실행 환경

Python 3.12와 의존성은 저장소 루트의 `pyproject.toml`과 `uv.lock`으로 관리합니다. 설치할 때는 `uv sync --locked --python 3.12 --group music` 또는 `uv sync --locked --python 3.12 --group text`를 사용합니다.

의존성을 바꿀 때는 두 파일을 같은 PR에 반영합니다. `uv lock --check --python 3.12`로 잠금 파일을 확인할 수 있습니다. 자세한 설치 및 실행 절차는 [음악팀 가이드](docs/music_setup.md)와 [텍스트팀 가이드](docs/text_setup.md)를 참고합니다.
