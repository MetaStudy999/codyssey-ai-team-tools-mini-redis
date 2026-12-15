# MP01~MP10 최종 평가 준비 안내

기준: main 병합 커밋 [820b134](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/commit/820b134eda233c2bda3a5e83fcc8622415eaf5d8). 공식 평가 점수, 학습자 직접 실습·발표, 독립 평가 결과는 확인되지 않았다. 제품 코드와 공식 원문 및 12장/12실습을 수정하지 않는다.

## 1. 평가 현장에서 바로 찾는 자료

| 공식 평가 영역 | 근거 | 준비 상태 |
|---|---|---|
| E01~E05 기능 | [실제 CLI 원본](../evidence/captures/cli-functional.txt), [오류 원본](../evidence/captures/cli-errors.txt), [통합 시험](../../tests/integration/test_integration.py), [보완 시험](../../tests/integration/test_final_review.py) | 기능 검증 |
| E06~E09 구현 구조 | [자료구조 실물 관계](../design/data-structures.md), [코드 읽기 지도](../design/code-reading-guide.md) | 학습자 설명 미확인 |
| E10~E14 핵심 기술 | [명령 흐름](../design/command-flow.md), [정합성 시험](../../tests/integration/test_invariants.py) | 학습자 설명 미확인 |
| E15~E17 확장·한계 | [공식 질문별 답변](answers.md#b5-1-e15), [성능 및 메모리 분석](../evidence/evaluation-readiness.md), 아래 개선 판단 | 학습자 설명 미확인 |

[원문 17문항](criteria.md) · [8개 요구사항 및 문항별 추적](traceability.md) · [현장 답변·재현 모음](EVALUATION_GUIDE.md). 기능 5개와 설명 12개를 구분한다. 신규 연습 질문은 공식 평가항목이 아니다.

## 2. 코드 읽기와 발표 준비

1. [코드 읽기 지도](../design/code-reading-guide.md) 및 [상태 변화 그림](../design/data-structures.md#세-자료구조의-동작을-눈으로-따라가기)을 따라 각 객체의 책임을 확인한다.
2. [9분 대본](../presentation/script.md)의 시간표와 [10개 명령 실제 시연](../presentation/demo.md)을 사용한다.
3. 예상 출력과 실제 실행을 구분한다. 터미널 화면 보조 자료는 가상 터미널 원본 텍스트를 렌더링한 것이며 학습자 화면을 촬영한 것이 아니다.
4. 공식 질문은 [모의 평가](rehearsal.md)에서 답을 보지 않고 설명한다. 면접형 추가 연습: “GET이 읽기 명령인데 왜 상태를 변경하는가?”, “왜 동일한 EXPIRE를 반복하면 힙만 커지는가?”, “TTL 만료는 왜 evicted_keys를 늘리지 않는가?” 답을 확인할 때는 E10~E14의 근거와 실제 코드로 돌아간다.
5. [학습자 기록](learner-rehearsal-record.md)은 본인이 실행한 사실만 기록한다. AI가 대신 기록하지 않는다.

실행 명령 (저장소 루트, Python 3.8 이상):

```bash
git rev-parse HEAD
python3 --version
python3 -B -X utf8 main.py
```

시연 명령은 프로그램 프롬프트에서 실행하고 quit으로 종료한다. 아래 검증은 셸에서 실행한다.

```bash
python3 -B -m unittest discover -s tests -v
python3 -B scripts/check_docs.py
python3 -B scripts/measure_coverage.py
```

## 3. TTL 개선 판단 — 구현 변경 보류

기존 [10,000회 실험](../evidence/captures/ttl-churn.json)은 유효 키 1개, 힙 원소 최대 10,000개, 배열 슬롯 최대 16,384개를 관측했다. 최종 만료 뒤 유효 키와 실제 힙 원소는 0이지만 배열 슬롯 수는 유지된다. 논리 메모리는 공식 UTF-8 합계이므로 슬롯 수와 별개다. 현재 지연 삭제는 원문의 허용 구현이며 정확한 만료 동작을 확인했다.

| 대안 | 장점 | 추가 부담 및 검증 |
|---|---|---|
| 현행 유지 | 단순하고 검증된 코드; 공식 범위 충족 | 장기 만료 반복 시 오래된 기록 및 배열 슬롯 누적 |
| 유효 기록만 주기적으로 재구성 | 무효 기록과 예약 배열 감소 | 전체 항목 검사 비용, 중복 동일 기한 처리, 한 명령에 정리 지연 집중 |
| 인덱스를 갖는 힙 | 키별 갱신·삭제 가능 | 키-힙 위치 동기화, 교환 때 인덱스 갱신, 구현·검증 비용 |
| 빈 힙 또는 낮은 사용률에서 배열 축소 | 빈 공간 감소 | 살아 있는 원소 복사 및 반복 확장/축소 비용; 무효 원소 자체는 해결하지 않음 |

추천: 제출 버전은 현행 유지. 후속 고급 실습에서는 유효 만료 키 수, 힙 원소 수와 슬롯 수를 각각 관측하고 재구성 전후 최대 RSS(상주 메모리), 명령 경과 시간, 동일 기한·덮어쓰기·삭제 후 재삽입·LRU 제거를 비교한다. 재구성은 현재 엔트리의 실제 기한으로 한 키에 하나의 레코드만 만들고 기존 만료 순서와 공식 메모리 산식을 유지해야 한다. 이 대안은 설계 제안이며 구현하거나 시험한 결과가 아니다.

## 4. 성능 수치 해석

[기존 3회 반복 결과](../evidence/captures/repeated-benchmark.json)의 10만 건 평균: SET 1.085047초, GET 0.703427초, 한꺼번에 만료 정리 0.697376초. 앞 두 시간에 100,000을 나누면 해당 입력 조건의 배치 처리율은 약 9.22만 SET/초, 14.22만 GET/초다. 정리 처리량은 CLI 명령 처리량으로 해석하지 않는다. 이는 새 측정이 아니고 이전 평균에서 계산한 값이다.

논리 바이트 688,890은 키와 값에만 해당한다. 10만 건 최대 RSS 평균 40,393.33 KiB와 빈 실행 최대 RSS 평균 11,349.33 KiB의 차이(29,044 KiB)는 프로세스 최고 사용량의 차이이지 순수 자료구조 크기가 아니다. 반복 시간 범위는 [실측 기록](../evidence/evaluation-readiness.md#반복-성능-측정)에 있다. 연산별 분포·꼬리 지연(P95/P99), 실제 Redis와의 비교는 측정하지 않았다.

## 5. 마무리 기준

- 이번 추가 시험과 종전 시험을 구분하고 [최종 보완 검증](../evidence/final-review.md)을 우선 확인한다.
- 공개 범위, 라이선스 및 제공 자료 재배포 허가를 변경하지 않는다. 제출 전 필요한 경우 사용자 확인 사항이다.
- 공식 채점, 사용자 직접 재현, 설명, 발표는 NOT_VERIFIED. 공식 점수 97점 또는 합격을 보장하지 않는다.
