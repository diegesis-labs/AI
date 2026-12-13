# 음악 메타데이터 보완 기록

## 목적과 결과

태그용 `autotagging_moodtheme.tsv`에는 제목·아티스트 이름·곡별 라이선스가 없다.
그러나 MTG 공식 저장소의 추가 파일에는 해당 정보가 있다.
`raw.meta.tsv`와 `audio_licenses.txt`를 곡 ID로 연결해 무보컬 114곡의 title·artist·license·
attribution을 모두 채웠다. 누락 및 미해결 항목은 0개다.
별도 Jamendo API 키나 웹 페이지 수집, 추정값·임시 이름은 사용하지 않았다.

| 납품 필드 | 원본 및 생성 규칙 |
| --- | --- |
| title | raw.meta.tsv의 TRACK_NAME |
| artist | raw.meta.tsv의 ARTIST_NAME |
| license | audio_licenses.txt의 곡별 Creative Commons URL을 규약의 SPDX 식별자로 변환 |
| attribution | 공식 곡별 저작자 표기와 라이선스 설명·URL을 보존하고 SPDX 식별자 추가 |

데이터셋 메타데이터의 CC 라이선스나 저장소 코드의 Apache 라이선스를 음원 라이선스로
대신 사용하지 않는다. 각 곡의 audio_licenses.txt 레코드가 기준이다.
이 기록은 공식 배포 자료의 값을 연결한 결과이며 현재 Jamendo 페이지를 전곡 재조회한 결과는 아니다.

## 원본 고정과 검증

MTG 저장소 커밋 `cafd8e20c265ed84f1e61f1c875327971f43a62f`에 고정했다.

| 원본 | SHA-256 |
| --- | --- |
| raw.meta.tsv | `bb1efa2876536cbe1a8b67db5dda15249ca144f0cff69e481b638803cbdc9aca` |
| audio_licenses.txt | `c207c476d1714dfc9061f5ae9f2047c0490bfaa5d861dc090acc786508948933` |

- [MTG 공식 저장소의 자료 설명](https://github.com/MTG/mtg-jamendo-dataset#metadata-files-in-data)
- [고정한 raw.meta.tsv](https://raw.githubusercontent.com/MTG/mtg-jamendo-dataset/cafd8e20c265ed84f1e61f1c875327971f43a62f/data/raw.meta.tsv)
- [고정한 audio_licenses.txt](https://raw.githubusercontent.com/MTG/mtg-jamendo-dataset/cafd8e20c265ed84f1e61f1c875327971f43a62f/audio_licenses.txt)

원본은 `data/meta/`에 저장한다. 내려받은 파일의 해시가 고정값과 다르면 중단한다.
파싱 후에는 다음을 검사한다.

1. 공식 메타데이터·라이선스 기록의 곡 ID 중복 여부.
2. 보컬 필터로 고른 114곡 각각의 메타데이터·라이선스 존재 여부.
3. ARTIST_ID·ALBUM_ID가 분석 입력의 ID와 일치하는지 여부.
4. 라이선스 파일의 `00/<ID>.mp3`가 분석용 `<ID>.low.mp3`와 같은 곡인지 여부.
5. 공식 저작자 표기의 제목·아티스트·곡 URL이 raw.meta.tsv의 값과 일치하는지 여부.
6. 곡 URL의 숫자 ID가 MTG track_id와 일치하는지 여부.
7. 모든 필수 문자열의 비어 있음·NUL·짝 없는 서로게이트 및 SPDX 허용 목록.

출처가 충돌하거나 필수값을 확인하지 못하면 파일 생성 또는 내보내기를 중단한다.
공란이나 다른 곡의 정보를 넣어 완료 상태로 처리하지 않는다.

## 변환 코드

[metadata.py](../src/diegesis_ai/music/metadata.py)가 수집·연결·검증을 담당한다.

| 함수 | 역할 |
| --- | --- |
| prepare_metadata | 고정 원본 다운로드·SHA-256 확인, 현재 무보컬 선택 목록 로딩 |
| build_track_metadata | 곡·아티스트·앨범·경로·저작자 표기를 대조해 보완 Parquet 생성 |
| license_to_spdx | CC URL을 규약 식별자와 국가 코드로 분리 |
| require_text | 필수 문자열의 비어 있음과 저장 불가 문자 검사 |
| load_track_metadata | 내보내기에 사용할 보완 Parquet의 필수값·라이선스·ID 중복 검사 |

일반 CC URL은 `/licenses/<조건>/<버전>/`을 `CC-<조건 대문자>-<버전>`으로 변환한다.
예를 들어 `/licenses/by-nc-sa/3.0/`은 `CC-BY-NC-SA-3.0`이다.
CC0와 PDM은 각각 `/publicdomain/zero/1.0/`, `/publicdomain/mark/1.0/` 경로에만 대응한다.
확인되지 않은 URL이나 허용 목록 밖의 값은 변환하지 않는다.

국가별 판은 계약에 따라 같은 버전의 일반 식별자로 적는다.
예를 들어 `/licenses/by-sa/2.5/si/`는 `CC-BY-SA-2.5`이며,
원래 URL과 `License jurisdiction: si`를 attribution에 보존한다.
메타데이터 Parquet의 license_url·license_jurisdiction에도 원본을 남긴다.

국가별 판 7곡의 분포는 fr 4곡, si 1곡, de 1곡, be 1곡이다.
곡의 제목·아티스트·원래 저작자 표기 문자열은 원문을 유지하며 번역하거나 다시 쓰지 않는다.

## 실행과 산출물

기본 입력 준비 명령은 음원 검증 후 메타데이터 보완까지 수행한다.

```bash
uv run python -m diegesis_ai.music.prepare
```

음원 준비를 마친 상태에서 메타데이터만 다시 만들려면 다음 명령을 사용한다.

```bash
uv run python -m diegesis_ai.music.metadata
```

설정 경로는 `output.track_metadata_path`이며 기본값은
`data/meta/moodtheme_00_track_metadata.parquet`이다.
설명 메타데이터는 모델 입력에 영향을 주지 않아 추론 설정 해시에 포함하지 않는다.
대신 납품 검증 보고서에 메타데이터 SHA-256과 내보내기 코드 커밋을 별도로 기록한다.

생성 파일은 다음과 같다.

- moodtheme_00_track_metadata.parquet: 114곡의 납품 필수값과 원본 URL·ID·출처 열.
- moodtheme_00_track_metadata.provenance.json: 원본 URL·커밋·해시, 생성 시각,
  라이선스 분포, 누락 수, 메타데이터 파일 해시.
- release/track_metadata.parquet 및 track_metadata.provenance.json: 납품 당시 스냅샷.

보완 Parquet SHA-256은
`2dd2595b56f8cd7cdd38358987929f9373ce9206e87270f0b058a18d6f20bc6a`다.
스냅샷 두 파일은 감사·재현용으로 release에 두며 백엔드 ZIP의 네 파일에는 포함하지 않는다.

## 114곡의 라이선스 분포

| SPDX 식별자 | 곡 수 |
| --- | ---: |
| CC-BY-NC-SA-3.0 | 52 |
| CC-BY-NC-ND-3.0 | 27 |
| CC-BY-SA-3.0 | 13 |
| CC-BY-NC-3.0 | 7 |
| CC-BY-ND-3.0 | 5 |
| CC-BY-NC-SA-2.0 | 4 |
| CC-BY-3.0 | 2 |
| CC-BY-NC-2.5 | 1 |
| CC-BY-SA-2.5 | 1 |
| CC-BY-SA-2.0 | 1 |
| CC-BY-NC-ND-2.0 | 1 |
| 합계 | 114 |

## 납품 묶음 갱신 결과

All-In-One과 MuQ-MuLan은 다시 실행하지 않고 기존 내부 구간·임베딩에서 export만 수행했다.
추론 코드 커밋은 `3c96bda`, 메타데이터 보완 및 내보내기 코드 커밋은 `a8757fd`다.
공란이던 이전 release는 `data/archive/moodtheme_00_mvp_v1_metadata_draft/`에 보관했다.
갱신한 현재 경로는 `data/runs/moodtheme_00_mvp_v1/release/`다.

| 항목 | 공란 초안 | 메타데이터 보완 후 |
| --- | ---: | ---: |
| 곡 수 | 114 | 114 |
| 필수 메타데이터 완비 곡 수 | 0 | 114 |
| 구간·벡터 수 | 502 | 502 |
| tracks.jsonl 바이트 | 16,276 | 48,692 |
| ZIP 바이트 | 1,503,036 | 1,507,659 |
| ZIP 내 네 파일의 압축 전 합계 바이트 | 1,677,526 | 1,709,942 |
| release 전체 바이트 | 255,726,463 | 255,779,913 |

구간 JSONL과 임베딩 Parquet은 보완 전후 파일 바이트가 동일하다.
재생 음원 114개도 이전 납품본 및 원본과 동일하다. 바뀐 것은 곡의 필수 메타데이터와
그에 따른 ZIP·검증 보고서·출처 스냅샷이다.

메타데이터 관련 테스트를 포함한 전체 45개 테스트가 통과했다.
국가별 CC 변환, CC0·PDM 구분, 미지원 라이선스, 출처 ID·저작자 표기 불일치,
빈 필수값·저장 불가 문자, 메타데이터 변경 시 추론 캐시 유지 등을 검사한다.
실제 ZIP CRC, 필수 문자열 114곡 전체, 구간·벡터·음원의 바이트 동일성도 별도로 대조했다.

현재 `bundle_schema_valid=true`, `track_metadata_complete=true`다.
음원의 오브젝트 저장소 업로드는 수행하지 않았으므로 `backend_ready=false`이며,
남은 차단 사유는 `audio_upload_not_verified` 하나다. 실제 서버 적재 통과를 뜻하지는 않는다.
외부 AI_CONTRACT.md는 변경하지 않았다.
