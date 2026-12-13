# AI 저장소 운영 가이드

## 기본 브랜치와 PR 보호

1. 저장소의 기본 브랜치를 `main`으로 설정합니다.
2. `main`을 대상으로 하는 Ruleset에서 PR을 통한 변경과 승인 1명을 요구합니다.
3. 필수 상태 검사에 `repository-check`를 지정하고, force push와 브랜치 삭제를 제한합니다.
4. 작업 브랜치에서 `main` 대상 PR을 열어 검사가 실행되는지 확인합니다. Draft PR은 리뷰 준비 상태로 변경하고 필수 승인과 상태 검사를 충족한 뒤 머지합니다.

## PR 자동 검사

[pr-check.yml](../.github/workflows/pr-check.yml)은 두 팀의 모든 `main` 대상 PR에서 변경 줄의 공백 오류, Git에 추가된 로컬 데이터·환경 파일, `pyproject.toml`과 `uv.lock`의 일치 여부를 검사합니다. 실험 정확도와 실제 모델 실행은 팀에서 확인한 뒤 PR 본문에 검증 결과를 남깁니다.

의존성을 변경한 경우에는 `pyproject.toml`과 `uv.lock`을 같은 PR에 담습니다. 팀별 설치 명령은 [음악팀 가이드](music_setup.md)와 [텍스트팀 가이드](text_setup.md)를 참고하세요.

## 파일 배치와 작업 흐름

실험과 Markdown 결과 기록은 `experiments/<팀>/<이슈번호>_<실험명>/`에 함께 둡니다. 재사용할 파이프라인 코드는 `src/diegesis_ai/<팀>/`, 실행 설정은 `configs/`, 테스트는 `tests/`에 해당 기능 PR로 추가합니다.

최신 `main`을 기준으로 작업 브랜치를 만들고, 작업 브랜치에서 PR을 열어 관련 Issue를 연결합니다. 브랜치 이름, 커밋 메시지와 리뷰 절차는 [협업 규칙](../CONTRIBUTING.md)을 따릅니다.
