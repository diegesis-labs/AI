# 보컬 곡 검출·제외 (Issue #2)

- 관련 Issue: #2 (음원 세그먼트 준비 중 보컬 곡 제외 단계)
- 노트북: [`experiments/music/2_vocal_detection.ipynb`](../../experiments/music/2_vocal_detection.ipynb)
- 적용 코드와 사용법: [`preprocessing/build_manifest.py`](../../preprocessing/build_manifest.py), [`preprocessing/README.md`](../../preprocessing/README.md)

## 목적

소설 BGM에는 보컬이 없는 곡만 쓴다. 검색된 10초 구간에 보컬이 없어도 원곡을 재생하다 보컬이 나올 수 있으므로, 보컬이 있는 곡을 **곡째로** 데이터셋에서 뺀다. 이 단계의 출력(`tracks.parquet`의 `is_instrumental`)이 구간 분할·임베딩 파이프라인(#12)의 입력이 된다.

## 방법

후보 검출 방법을 적은 데이터로 비교했다.

- 정답이 있는 데이터: MUSDB18 7초 샘플 (원곡 = 보컬 있음, 반주 = 보컬 없음)
- 정답이 없는 데이터: MTG-Jamendo raw_30s `00/`에서 무작위 60곡 (보컬 태그 곡 20곡을 대리 정답으로 사용)
- 후보: Essentia voice/instrumental(설계 문서 후보), MuQ-MuLan 텍스트 점수, MuQ-MuLan 임베딩 + 선형분류, AST. Demucs는 너무 느려 MUSDB 확인까지만 했다.
- 곡 판정: 곡 전체를 10초 창으로 보고 창 점수의 최댓값으로 판정. 임계값은 MUSDB train의 Youden 기준.

## 결과

| 방법 (Youden 기준 · 최댓값) | MUSDB AUC | Instrumental 정밀도 (MUSDB) | 태그 곡 검출 (/20) | 60곡 중 남는 곡 | 처리 시간/음원 길이 |
| --- | --- | --- | --- | --- | --- |
| Essentia | 0.831 | 0.821 | 17 | 34 | 0.025 |
| **MuQ 텍스트** | **0.998** | **1.000** | **19** | 25 | 0.154 |
| MuQ 선형분류 | 0.998 | 0.960 | 16 | 34 | 0.154 |
| AST | 0.798 | 0.667 | 16 | 37 | 0.094 |

**선택**: 보컬 관련 태그 필터 → MuQ-MuLan 텍스트 점수(`cos(오디오, "vocals, singing voice") − cos(오디오, "instrumental background music")`), 임계값 0.0554, 창 하나라도 넘으면 보컬 곡.
정답 데이터와 태그 곡 양쪽에서 보컬을 가장 잘 잡고, 검색에 쓸 임베딩 모델과 같은 모델이다. 대신 가장 많이 뺀다.

## 실제 데이터 적용

| 데이터 | 곡 수 | Instrumental | 태그로 제외 | 오디오로 제외 |
| --- | --- | --- | --- | --- |
| raw_30s 00/ | 586 | 252곡 (15.0시간) | 39 | 295 |
| autotagging_moodtheme audio-low 00/ (raw_30s 00/의 부분집합) | 202 | 114곡 (5.9시간) | 8 | 80 |

설정과 경계선 곡 분포, M1 실행 메모는 `preprocessing/README.md` 8장에 있다.

## 검증 범위와 한계

- Jamendo 곡에는 사람이 확인한 정답이 없다. Jamendo에서의 정확도는 보컬 태그 곡(대리 정답)으로만 확인했다.
- 설정이 제외 쪽으로 기울어 있다. 오디오 판정 547곡 중 55곡이 임계값 근처(0.04~0.07)다. 너무 많이 빠진다고 판단되면 재추론 없이 `--rejudge`로 임계값이나 집계 방식(`--agg run`)만 바꿔 다시 판정할 수 있다.
- 노트북은 Python 3.11 별도 환경에서 실행했다. 스크립트는 레포 공통 환경(Python 3.13, `transformers==4.57.6`)에서도 같은 곡 2개의 창별 점수가 완전히 같았다.
- 아직 하지 않은 것: 청취로 판정 결과를 표본 검수하기, 00/ 외 폴더에 적용하기.
