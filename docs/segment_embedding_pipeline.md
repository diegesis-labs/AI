# 음악 MVP 파이프라인

산출물의 기준은 [AI_CONTRACT.md](AI_CONTRACT.md)의 음악 묶음 규격 v1이다.
해당 파일은 외부 계약 원문이므로 수정하지 않는다. 구현 정책과 계약 대비 예외는 이 문서에,
완료된 전체 실행의 근거는 [MVP v1 검증 기록](music_mvp_v1_validation.md)에 기록한다.
이 문서는 2026-12-13 기준 입력·후처리·실행 정책을 기록한다.
이전 실험은 [raw_30s 개발 이력](archive/raw_30s_development.md)으로 분리한다.

## 입력과 선별

- 공식 `autotagging_moodtheme_audio-low-00.tar`와 `autotagging_moodtheme.tsv`를 사용한다.
- 아카이브 SHA-256: `848b0e7e65604f9d6060adf671a2e9373762a909a0c32bc60eb2d1634126a993`.
- `data/raw/moodtheme_audio_low/00/*.low.mp3` 202곡을 공식 파일별 checksum과 대조한다.
- 외부 판정 원본은 `data/inputs/vocal_filter/moodtheme_00/`에 보관한다.
- 판정 매니페스트가 `00/` 카탈로그 전체와 정확히 대응하는지 검증한다.
- `is_instrumental`이 명시적으로 true인 114곡만 고른다. null·중복 ID·경로 불일치는 오류다.
- raw_30s 고음질 파일로 만든 보컬 판정은 선별에만 사용한다. 기존 창별 임베딩과 길이는
  새 구간 임베딩·재생 경계로 재사용하지 않는다.
- `duration_ms`와 구간 경계는 새 audio-low 음원의 실제 프레임 길이를 기준으로 한다.
- 제목·아티스트는 공식 `raw.meta.tsv`, 곡별 라이선스와 저작자 표기는 공식
  `audio_licenses.txt`에서 연결한다. 필수값은 공란으로 내보내지 않는다.
  출처 고정과 변환 코드는 [메타데이터 보완 기록](music_metadata_enrichment.md)을 따른다.

## 구조 분석과 병합

All-In-One `harmonix-all`과 추론 호환 fork의 고정 커밋
`c83bc00800fe5e6edf568ace427fd35587d7d567`을 사용한다. 현재 장치는 CPU다.

1. 원본 분석을 곡별 JSON 캐시에 저장한다. 원래의 모든 경계·라벨·비트가 남는다.
2. 유한성, 양수 길이, 순서, 공백·중첩, 허용 라벨을 검증한다.
3. 마지막 끝 경계가 실제 음원보다 10ms 이하로 긴 경우만 실제 끝으로 보정한다.
4. 유효하고 끝·시작 경계가 일치하는 같은 라벨의 연속 구간을 합친다.
   예: intro 1–11초, intro 11–17초, intro 17–24초 → intro 1–24초.
5. 첫 원본 구간 ID를 유지하고 `source_segment_indices`로 원본 구간들을 추적한다.
6. 병합 후 50ms 미만 구간은 임베딩을 건너뛰고 최종 구간·벡터에서 함께 제외한다.

라벨은 완전히 같은 문자열끼리만 합친다. 공백·중첩을 임의로 메우지 않는다.
`start`, `end`도 시간 범위를 가진 라벨이며 별도 전면 제외하지 않는다.
114곡의 최종 start 중앙값은 1.09초, end 중앙값은 4.077초다.
길이 분포와 병합 전후 비교는 [전체 처리·검증 기록](music_mvp_v1_validation.md)에 정리한다.

## 구간 임베딩

- `muq==0.1.0`, `transformers==4.47.1`, Python 3.12, float32.
- 모델: `OpenMuQ/MuQ-MuLan-large`, revision `2e01c796b71dca71b45251384c04cd7b237c9020`.
- 모델 입력: 모노 24kHz. 재생용 MP3는 리샘플링하거나 재인코딩하지 않는다.
- 병합한 구간 파형 전체를 전달한다. 10초 창 처리·평균은 모델 네이티브에 맡긴다.
- 평균 결과를 최종 L2 정규화하여 구간당 512차원 벡터 하나를 만든다.
- 구간이나 스니펫 오디오 파일은 생성하지 않는다.
- 실패한 구간은 내부 상태로 남지만, 추론 오류가 있으면 release를 만들지 않는다.
- 내부 임베딩에는 실제 음원 SHA-256과 모델·설정 해시·코드 버전을 남긴다.

## 실행과 재시작

실행 명령은 [README](../README.md)에 있다. 기본 실행은 무보컬 전체다.
매 실행 `data/runs/<run_id>/`를 만들며 이전 결과를 덮어쓰지 않는다.
내부 Parquet 스키마 v2와 백엔드 묶음 규격 v1은 별도다.

- 구조 캐시: `data/cache/moodtheme_00/allinone/<track_id>.json`.
- 임베딩 캐시: `data/cache/moodtheme_00/embeddings/<track_id>.parquet`.
- 캐시 입력·모델·후처리 설정이 달라지면 재사용을 거절한다.
- 임베딩 오류가 남은 곡은 다시 실행하면 재시도한다.
- 재실행은 새 폴더에서 완료된 캐시를 재조립한다.
- 단계별 실행은 같은 run 폴더와 동일한 선택 범위를 사용한다.
- 모델은 필요한 첫 곡에서 로딩하고 이후 곡에서 재사용한다.

## 계약용 산출물

`release/`는 계산 결과를 검증한 뒤 임시 폴더에서 완성하여 게시한다.
ID 중복·참조 무결성, 구간당 벡터 하나, 512차원·유한값·L2 정규화,
원본 음원 해시, 실제 음원 기준 밀리초 경계, ZIP 크기를 검사한다.

- `manifest.json`: music, schema_version_no=1, 모델 이름 `muq-mulan`, dim=512.
- `tracks.jsonl`: 안정된 MTG track_id, 실제 duration_ms, `<track_id>.mp3` 이름.
- `segments.jsonl`: id, track_id, start_ms, end_ms. 선택 평가 라벨은 만들지 않는다.
- `segment_embeddings.muq-mulan.parquet`: id, embedding 두 컬럼.
- 네 파일을 ZIP 최상위에 deflate로 압축한다.
- ZIP 30,000,000바이트, 압축 전 100,000,000바이트를 넘으면 곡 단위로 나눈다.
- `audio/`에는 이름만 `<track_id>.mp3`로 바꾼 동일 바이트의 원본 음원을 복사한다.
- `audio_upload.jsonl`에는 원본 경로·업로드 키·checksum을 기록한다.
- `validation_report.json`에는 선택 수·구간 수·제외 사유·묶음 크기·적재 차단 사유를 기록한다.

**메타데이터 정책:** MTG의 공식 추가 자료에서 114곡의 필수값을 모두 확인했다.
출처 곡 ID·아티스트 ID·앨범 ID·음원 경로·저작자 표기를 대조하고, CC URL을 규약의
SPDX 식별자로 변환한다. 원래 URL과 국가별 판 정보는 보존한다.
필수 문자열이 비거나 허용 목록 밖의 라이선스면 내보내기를 중단한다.
메타데이터 파일과 출처 기록은 release에 함께 복사하되 백엔드 ZIP에는 넣지 않는다.
메타데이터는 임베딩 계산과 무관하므로 output 설정으로 관리하고 추론 설정 해시에서 제외한다.
`bundle_schema_valid=true`, `track_metadata_complete=true`이며 남은 차단 사유는 음원 업로드 미확인이다.

## MVP v1 완료 상태

`data/runs/moodtheme_00_mvp_v1/`의 114곡 전체 처리가 정상 종료됐다.
원본 1,173구간 → 병합 549구간 → 50ms 미만 47구간 제외 → 최종 502구간·벡터다.
구간 검증 오류와 실제 추론 오류는 0개이며, 음원 복사본 114개의 SHA-256도 원본과 일치한다.
코드·자동 테스트·데이터 선별·전체 추론·로컬 산출물 생성은 완료했다.
공식 자료를 이용한 메타데이터 보완과 묶음 재생성도 완료했다. 기존 502개 구간·벡터 및
음원 114개의 바이트는 보완 전후 동일하다. 오브젝트 저장소 업로드와 백엔드 실제 적재 검증은 남아 있다.

## 출처

- [MTG 공식 저장소](https://github.com/MTG/mtg-jamendo-dataset)
- [공식 moodtheme audio-low 배포](https://cdn.freesound.org/mtg-jamendo/autotagging_moodtheme/audio-low/)
- [All-In-One 원본](https://github.com/mir-aidj/all-in-one)
- [추론 fork](https://github.com/openmirlab/all-in-one-infer)
- [MuQ 공식 구현](https://github.com/tencent-ailab/MuQ)
