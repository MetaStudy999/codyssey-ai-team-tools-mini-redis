# 네이토 사전평가 보완 (NP01~NP10)

**최신 상태:** [2026-12-16 05:56:45 네이토 결과 및 교안 최신화](curriculum-readiness.md). 이전 사전평가 및 시험 결과는 해당 시점 기록이다.

## 평가 결과 및 범위

사용자가 전달한 코디세이 네이토 AI 사전평가, 2026-12-16 05:41:52 KST: 94%, 16/17 PASS, E16 FAIL(샤딩/병렬화 및 I/O 제한 설명 누락). 공식 평가 문항의 원문을 변경하지 않고, 제공된 사전평가 결과와 후속 개선을 구분한다. 네이토 시스템에 직접 접속해 재평가하거나 점수를 검증하지 않았다. 목표 17/17은 예상 목표이며 결과가 아니다.

기준 main [6ad4a70](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/commit/6ad4a707f3fa523040bcdb1b476b07e46bcac1c6). 제품 코드, 공식 미션·평가 원문, 12장 교안/12실습, 기존 79개 시험, 기존 CI 그대로 보존. 클라우드 작업 공간에서 단일 ChatGPT 실행기가 순차 작업했다. 독립 평가 및 학습자 직접 재현·발표는 미확인이다.

## 17개 문항별 추적

| 문항 | 제공된 결과 | 보완 및 근거 |
|---|---|---|
| E01 | PASS | [SET/GET LRU 갱신 조건·통합시험](answers.md#b5-1-e01) |
| E02 | PASS | [한도 경계·한 번의 SET에서 복수 제거 및 반복 초과](answers.md#b5-1-e02) |
| E03 | PASS | [INFO 세 필드 순서와 개행 계약](answers.md#b5-1-e03) |
| E04 | PASS | [TTL 반환과 실제 삭제·바이트 차감 연계](answers.md#b5-1-e04) |
| E05 | PASS | [표준 오류 4개 비교 및 복구 로그](answers.md#b5-1-e05) |
| E06 | PASS | [여섯 연산의 O(1) 조건](answers.md#b5-1-e06) |
| E07 | PASS | [UTF-8 누적 해시에서 인덱스 계산까지](answers.md#b5-1-e07) |
| E08 | PASS | [체이닝과 재해싱 시 기존 노드 재사용 예시](answers.md#b5-1-e08) |
| E09 | PASS | [부하율 0.75 초과·재배치 비용·경계 시험](answers.md#b5-1-e09) |
| E10 | PASS | [해시맵 및 LRU 참조 관계 그림](answers.md#b5-1-e10) |
| E11 | PASS | [해시 조회 평균 O(1)과 노드 이동 O(1)의 조건 분리](answers.md#b5-1-e11) |
| E12 | PASS | [최소 힙 및 지연 삭제 이점·한계](answers.md#b5-1-e12) |
| E13 | PASS | [메모리 차감과 evicted_keys 증가 흐름](answers.md#b5-1-e13) |
| E14 | PASS | [GET 순서 6단계](answers.md#b5-1-e14) |
| E15 | PASS | [LFU 동률 처리 및 빈도 감쇠 설계](answers.md#b5-1-e15) |
| E16 | FAIL | [직접 답변](answers.md#b5-1-e16) · [샤딩·프로세스 병렬화·입출력 제한 및 검증 설계](../design/scaling-100k.md) |
| E17 | PASS | [공식 채점과 별도 메모리 성능 비교 기준 분리](answers.md#b5-1-e17) |

모든 행의 보완 자료 작성 완료. 네이토 재평가 상태는 17개 모두 NOT_VERIFIED이며 이전 사전평가 결과를 변경하지 않는다.

## 단계별 보완 결과

| ID | 작업 및 근거 |
|---|---|
| NP01 | 이 보고서에 제공된 결과 보존, 17문항 보완 연결 |
| NP02 | E01/E04/E14 명령 흐름과 기존 통합/CLI/TTL 검증 근거 연결 |
| NP03 | E02/E13 경계·복수 제거·연속 초과 검증; [신규 시험](../../tests/integration/test_nato_review.py) |
| NP04 | E03/E05 [출력 명세 및 오류 비교](../design/command-spec.md) |
| NP05 | E06~E11 해시/리스트/복잡도 및 [역할 그림](../design/architecture.md) |
| NP06 | E12~E14 [자동 제거 흐름](../design/command-flow.md#자동-제거-흐름) 및 만료 힙 한계 |
| NP07 | E15 LFU 동률·감쇠 설계(미구현) |
| NP08 | E16 [병목별 개선 방안](../design/scaling-100k.md), 직접 답변·현장 안내·설명·재현·심화 문서 보강(분산 확장은 설계 제안) |
| NP09 | E17 공식 UTF-8 산식 유지, 오버헤드/RSS 비교 모델 구분 |
| NP10 | 기존 제품 및 교안 보존 확인, 시험·문서 검증, GitHub 후보와 병합 검증 경로 연결 |

## 실제 작업 공간 검증

Python 3.12.16에서 `python3 -B -m unittest discover -s tests -v`: 80/80 PASS(기존 79개 + 신규 E02 시험 1개). 신규 시험의 한도 6바이트에서 최초 제거 0, 한 번의 큰 SET 성공 후 제거 2, 다음 SET 성공 후 누적 제거 3 및 사용량 6을 확인했다.

`python3 -B -m benchmarks.measure_engine 1000`: 1,000건 저장·조회·만료 정리 PASS, 정리 뒤 키/메모리/자동 제거 수 0. 기존 10만 건 실측을 재사용했으며 확장 설계 및 성능 향상을 실측했다고 주장하지 않는다.

`python3 -B scripts/check_docs.py`: 1,076개 로컬 링크 경로 및 483개 Markdown 제목 앵커, 12장/12실습, 5개 문서의 17개 평가 ID 검증. 6개 문항별 문서의 공식 질문 문구 및 순서를 원문과 대조하여 각각 17/17 일치 확인. 외부 링크 접근 및 공식 채점은 이 검사의 대상이 아니다.

[후보 및 최종 main GitHub Actions](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions)에서 원격 Python 3.8·3.12 검증 상태를 별도로 확인한다. 현재 문서의 작업 공간 수치와 원격 실행 결과를 구분한다.
