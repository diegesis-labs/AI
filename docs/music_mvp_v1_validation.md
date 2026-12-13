# 음악 MVP v1 전체 실행 검증 기록

## 기준과 완료 범위

이 기록은 `data/runs/moodtheme_00_mvp_v1/`에서 완료된 실제 114곡 실행에 대한 것이다.
소량 테스트 결과를 전체 처리 결과로 대신하지 않는다.

- 추론 코드 커밋: `3c96bda029978b047d52675743539c4dad09b523`.
- 실행 ID: `20261213T071359Z-8491421f`.
- 기준 규격: 외부 문서 [AI_CONTRACT.md](AI_CONTRACT.md)의 음악 묶음 v1.
- 계약 원문 SHA-256: `a805f8e27315e38756e986dba8d6f2d32d26952854cb6c57740378ada76ca651`.
- 계약 원문은 수정하지 않았다. 공란 메타데이터는 사용자 합의에 따른 산출물 정책이다.
- `all.completed.json`과 종료 코드 0을 확인했다.

구현, 입력 준비·선별, 전체 구조 분석·임베딩, 음악 묶음 생성, 로컬 검증을 완료했다.
백엔드에 실제로 적재된 상태는 아니다.

## 입력 검증

공식 `autotagging_moodtheme_audio-low-00.tar`를 새로 다운로드했다.
아카이브 SHA-256과 압축 해제한 202곡의 공식 트랙별 SHA-256 대조를 모두 통과했다.
검증 정보는 `data/raw/moodtheme_audio_low/source_verification.json`에 있다.

외부 판정 원본은 `data/inputs/vocal_filter/moodtheme_00/`에 보존했다.
매니페스트 202행 중 `is_instrumental=true`인 114곡만 선택했으며,
전체 실행의 `run.json` 선택 목록과 최종 `tracks.jsonl`의 114개 ID가 일치함을 확인했다.
외부 판정 매니페스트 SHA-256은
`f3f573b67e8a7ee546ec81c91268206d5976b3335a36d6964bf71abaec2b667b`다.

기존 raw_30s 음원·개발 캐시·50곡 결과는 `data/archive/raw_30s_development/`에 보관했다.
현재 MVP 분석에서는 이 음원과 기존 창별 보컬 판정 임베딩을 사용하지 않는다.

## 전체 처리 결과

| 항목 | 확인 값 |
| --- | ---: |
| 선택 및 최종 곡 수 | 114 |
| All-In-One 원본 구간 수 | 1,173 |
| 병합 후 내부 구간 수 | 549 |
| 원본 구간 둘 이상을 합친 그룹 수 | 211 |
| 유효하지 않은 구간 수 | 0 |
| 50ms 미만으로 제외한 구간 수 | 47 |
| 실제 임베딩 추론 오류 수 | 0 |
| 최종 구간 수 | 502 |
| 최종 벡터 수 | 502 |
| 벡터 차원 | 512 |
| L2 norm 최솟값 | 0.9999999305 |
| L2 norm 최댓값 | 1.0000000912 |
| All-In-One 곡별 캐시 수 | 114 |
| 임베딩 곡별 캐시 수 | 114 |

내부 임베딩 549행의 상태는 success 502행, skipped_too_short 47행이다.
제외한 47개는 `segments.jsonl`과 최종 임베딩 양쪽에서 함께 빠졌다.
제외 사유와 ID는 `release/validation_report.json`에 남아 있다.

## 최종 산출물과 별도 대조

산출물 루트는 `data/runs/moodtheme_00_mvp_v1/release/`다.

- `bundle_001/manifest.json`, `tracks.jsonl`, `segments.jsonl`,
  `segment_embeddings.muq-mulan.parquet`.
- 위 네 파일만 ZIP 최상위에 담은 `music_bundle_001.zip`.
- 이름만 `<track_id>.mp3`로 바꾸어 복사한 `audio/`의 음원 114개.
- `audio_upload.jsonl`, `validation_report.json`.

전체 실행 종료 후 다음을 별도 읽기 검증으로 재확인했다.

- 최종 구간 ID 502개가 중복 없이 벡터 ID와 정확히 일치한다.
- 최종 임베딩은 `id`, `embedding` 두 컬럼이며 모든 벡터의 값이 유한하고 L2 정규화돼 있다.
- 모든 구간의 `0 <= start_ms < end_ms <= duration_ms`가 성립한다.
- 원본과 납품용 음원 114개의 SHA-256이 각각 일치한다.
- ZIP CRC 검사에 문제가 없으며, 파일 내용이 압축 전 네 파일과 일치한다.
- ZIP의 모든 파일은 deflate 방식이다.
- ZIP 크기는 1,503,036바이트, 압축 전 파일 합계는 1,677,526바이트다.
  규격의 30MB·100MB 상한을 모두 충족한다.
- 구현 자동 테스트 26개와 Ruff 검사를 통과했다.

실제 데이터를 읽는 구간 재생 품질·무보컬 판정의 정확도는 이 파일 형식·무결성 검증과 별개다.
원본 곡을 사람이 모두 청취해 품질을 승인한 결과로 해석하지 않는다.

## 백엔드 연동 전 남은 사항

검증 보고서의 `backend_ready=false`는 다음 두 사유 때문이다.

1. 사용자가 요청한 대로 MTG TSV에 없는 title·artist·license·attribution을 공란으로 두었다.
   특히 artist·license·attribution은 백엔드의 필수 조건을 충족하지 않는다.
2. 외부 오브젝트 저장소에 음원을 올리거나 그 존재 여부를 검증하지 않았다.

이 항목들을 완료한 것으로 표시하지 않는다. 현재 ZIP은 구간·벡터의 실제 결과를 담고 있지만,
수정 없이 백엔드 적재에 성공하는 묶음으로 보장하지 않는다.
메타데이터를 보완할 때 내부 분석 기록이나 계약 원문을 임의로 바꾸지 않고,
동일 음원·구간·벡터의 대응을 유지한 새 납품 묶음으로 검증해야 한다.

실제 데이터·음원·ZIP·Parquet은 Git 제외 대상이다. 커밋은 소스·설정·문서·테스트를 보관하며,
산출물을 다른 환경에서 사용하려면 별도로 전달해야 한다.
