# B5-1 실전 평가 현장 안내

**최신 상태:** [2026-12-16 05:56:45 네이토 결과 및 교안 최신화](curriculum-readiness.md). 이전 사전평가 및 시험 결과는 해당 시점 기록이다.

[네이토 사전평가 문항별 보완](nato-preassessment-20261216.md) · [최종 평가 준비](final-review.md) · [79개 시험 및 최신 줄 측정](../evidence/final-review.md) · [실제 CLI·반복 성능](../evidence/evaluation-readiness.md) · [학습자 직접 실습·발표 기록 양식](learner-rehearsal-record.md) · [코드 읽기 지도](../design/code-reading-guide.md)
평가 추적 ID로 검색하여 핵심 답변 → 기술 설명 → 근거 → 재현 → 심화 순으로 확인한다. 실제 근거가 없는 항목은 미확인으로 기록한다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [실행 기록](../progress.md#시험-명령과-결과).

## 사전 점검

Python 3.8 이상, 구현 진입점 및 현재 커밋 확인 후 새 테스트 세션과 가상 데이터를 사용한다. dict/set/collections 금지 범위는 원문 기준으로 점검한다. 저장소 루트에서 `python3 -B main.py`로 실행한다.
코드/증거 검색 10초, 재현 시작 30초는 자체 훈련 목표이다. TTL 대기 및 성능 측정은 별도 시간 관리. 실패 시 입력과 로그 보존, 새 세션으로 복구한다. 실제 확보한 대체 캡처만 사용한다.

[체크리스트](checklist.md) · [모의 평가](rehearsal.md) · [CLI 시연](../presentation/demo.md) · [발표 슬라이드](../presentation/slides.md)

기술 검증은 Python 3.8.20과 3.12.3의 기존 시험 기록을 기준으로 한다. 학습자 직접 재현·설명과 공식 인수는 NOT_VERIFIED다.

## B5-1-E01

**공식 질의:** String 타입 기본 동작: SET, GET, DEL, EXISTS, DBSIZE, KEYS 명령어가 모두 정상 동작하는가?

**핵심 답변** · SET은 저장, GET은 조회, DEL은 삭제, EXISTS는 존재 확인, DBSIZE는 키 수, KEYS는 전체 키를 반환한다. 만료 키는 먼저 정리한다.

**학습:** 6·9·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R05 / B5-1-T05

[answers](answers.md#b5-1-e01) · [explanations](explanations.md#b5-1-e01) · [evidence](evidence.md#b5-1-e01) · [reproduction](reproduction.md#b5-1-e01) · [expert-qa](expert-qa.md#b5-1-e01)

**제품 근거** · `Engine.execute`와 `MemoryEngine._set`. [문자열 엔진](../../src/core/engine.py) · [저장 경로](../../src/core/memory_engine.py)

[직접 수행 체크](checklist.md#b5-1-e01) · [모의 평가](rehearsal.md#b5-1-e01)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E02

**공식 질의:** LRU 자동 제거: maxmemory 설정 후 제한 초과 시 가장 오래된 키가 자동 제거되는가?

**핵심 답변** · 메모리 제한 초과 시 가장 오래 사용하지 않은 키를 먼저 제거한다. 성공한 SET/GET에서 최근 사용 순서를 갱신한다.

**학습:** 3·4·7·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e02) · [explanations](explanations.md#b5-1-e02) · [evidence](evidence.md#b5-1-e02) · [reproduction](reproduction.md#b5-1-e02) · [expert-qa](expert-qa.md#b5-1-e02)

**제품 근거** · `MemoryEngine._evict`가 LRU 꼬리를 제거한다. [메모리 엔진](../../src/core/memory_engine.py)

[직접 수행 체크](checklist.md#b5-1-e02) · [모의 평가](rehearsal.md#b5-1-e02)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E03

**공식 질의:** 메모리 정보 확인: INFO memory에서 used_memory/maxmemory/evicted_keys가 규칙에 맞게 출력되는가?

**핵심 답변** · used_memory는 모든 키·값의 UTF-8 바이트 합, maxmemory는 한도, evicted_keys는 자동 제거 누적 수다. 자료구조 오버헤드는 제외한다.

**학습:** 7장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e03) · [explanations](explanations.md#b5-1-e03) · [evidence](evidence.md#b5-1-e03) · [reproduction](reproduction.md#b5-1-e03) · [expert-qa](expert-qa.md#b5-1-e03)

**제품 근거** · `entry_bytes`와 메모리 정보 출력. [메모리 엔진](../../src/core/memory_engine.py)

[직접 수행 체크](checklist.md#b5-1-e03) · [모의 평가](rehearsal.md#b5-1-e03)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E04

**공식 질의:** TTL 관리: EXPIRE/TTL 규칙이 동작하며 만료된 키가 적절히 제거되는가?

**핵심 답변** · EXPIRE는 만료 시각을 설정하고 TTL은 남은 초·-1(만료 없음)·-2(없는 키)를 반환한다. 만료 키는 없는 키로 취급한다.

**학습:** 5·8·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e04) · [explanations](explanations.md#b5-1-e04) · [evidence](evidence.md#b5-1-e04) · [reproduction](reproduction.md#b5-1-e04) · [expert-qa](expert-qa.md#b5-1-e04)

**제품 근거** · `TTLEngine._execute_args`와 `Engine._purge`. [TTL 엔진](../../src/core/ttl_engine.py) · [만료 정리](../../src/core/engine.py)

[직접 수행 체크](checklist.md#b5-1-e04) · [모의 평가](rehearsal.md#b5-1-e04)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E05

**공식 질의:** 에러 처리: 잘못된 명령/인자/정수 오류/OOM이 표준 형식으로 출력되는가?

**핵심 답변** · 잘못된 명령·인자 수·정수 오류·단일 엔트리 OOM을 표준 오류 형식으로 처리하고 REPL을 유지한다.

**학습:** 7·9·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R01 / B5-1-T01; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e05) · [explanations](explanations.md#b5-1-e05) · [evidence](evidence.md#b5-1-e05) · [reproduction](reproduction.md#b5-1-e05) · [expert-qa](expert-qa.md#b5-1-e05)

**제품 근거** · 문자열 명령 인자와 알 수 없는 명령은 `Engine._execute_args`, OOM은 `MemoryEngine._set`에서 검사한다. [명령 처리](../../src/core/engine.py) · [메모리 엔진](../../src/core/memory_engine.py) · [TTL 엔진](../../src/core/ttl_engine.py)

[직접 수행 체크](checklist.md#b5-1-e05) · [모의 평가](rehearsal.md#b5-1-e05)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E06

**공식 질의:** 이중 연결 리스트의 노드 구조(prev, next, data)와 핵심 메서드들이 O(1)로 동작하도록 어떻게 구성했는지 설명할 수 있는가?

**핵심 답변** · 노드는 prev/next/data를 가진다. 머리·꼬리 및 노드 참조를 유지하면 노드 위치를 이미 아는 삽입·삭제·이동은 포인터 몇 개를 바꾸므로 O(1)이다.

**학습:** 3장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02

[answers](answers.md#b5-1-e06) · [explanations](explanations.md#b5-1-e06) · [evidence](evidence.md#b5-1-e06) · [reproduction](reproduction.md#b5-1-e06) · [expert-qa](expert-qa.md#b5-1-e06)

**제품 근거** · `Node`, `_detach` 및 `move_to_front`. [이중 연결 리스트](../../src/structures/linked_list.py)

[직접 수행 체크](checklist.md#b5-1-e06) · [모의 평가](rehearsal.md#b5-1-e06)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E07

**공식 질의:** 해시맵에서 직접 설계한 해시 함수가 어떤 입력을 받아 어떤 과정을 거쳐 인덱스를 만드는지 설명할 수 있는가?

**핵심 답변** · 키의 UTF-8 바이트를 31배씩 누적해 하위 32비트를 남기고 버킷 수로 나눈 나머지를 사용한다.

**학습:** 4장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R03 / B5-1-T03

[answers](answers.md#b5-1-e07) · [explanations](explanations.md#b5-1-e07) · [evidence](evidence.md#b5-1-e07) · [reproduction](reproduction.md#b5-1-e07) · [expert-qa](expert-qa.md#b5-1-e07)

**제품 근거** · `HashMap._hash`와 `_index`. [해시맵](../../src/structures/hash_map.py)

[직접 수행 체크](checklist.md#b5-1-e07) · [모의 평가](rehearsal.md#b5-1-e07)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E08

**공식 질의:** 충돌 해결을 체이닝 방식으로 어떻게 구현했는지(버킷 내부 구조 선택 포함) 설명할 수 있는가?

**핵심 답변** · 같은 버킷의 서로 다른 키를 단일 연결 체인에 둔다. 버킷을 고른 뒤 원래 키로 비교한다.

**학습:** 3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R03 / B5-1-T03

[answers](answers.md#b5-1-e08) · [explanations](explanations.md#b5-1-e08) · [evidence](evidence.md#b5-1-e08) · [reproduction](reproduction.md#b5-1-e08) · [expert-qa](expert-qa.md#b5-1-e08)

**제품 근거** · `Entry.next`, `_find`와 `remove`. [해시맵](../../src/structures/hash_map.py)

[직접 수행 체크](checklist.md#b5-1-e08) · [모의 평가](rehearsal.md#b5-1-e08)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E09

**공식 질의:** 로드 팩터 0.75 초과 시 “버킷 2배 확장”을 어떤 절차로 수행하는지 설명할 수 있는가?

**핵심 답변** · 부하율은 저장 키 수/버킷 수이다. 0.75 초과 시 버킷을 두 배 확장하고 새 크기에 맞춰 기존 키를 다시 배치한다.

**학습:** 4장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R03 / B5-1-T03

[answers](answers.md#b5-1-e09) · [explanations](explanations.md#b5-1-e09) · [evidence](evidence.md#b5-1-e09) · [reproduction](reproduction.md#b5-1-e09) · [expert-qa](expert-qa.md#b5-1-e09)

**제품 근거** · `put`의 부하율 조건과 `_resize`. [해시맵](../../src/structures/hash_map.py)

[직접 수행 체크](checklist.md#b5-1-e09) · [모의 평가](rehearsal.md#b5-1-e09)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E10

**공식 질의:** LRU 구현에서 “해시맵 + 이중 연결 리스트”가 각각 어떤 역할을 하고, 왜 둘 다 필요한지 설명할 수 있는가?

**핵심 답변** · 해시맵은 키→값/노드의 빠른 참조를 제공하고 이중 연결 리스트는 최근 사용 순서를 저장한다. 서로 결합해 조회와 순서 갱신을 효율화한다.

**학습:** 3·4·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e10) · [explanations](explanations.md#b5-1-e10) · [evidence](evidence.md#b5-1-e10) · [reproduction](reproduction.md#b5-1-e10) · [expert-qa](expert-qa.md#b5-1-e10)

**제품 근거** · 엔트리의 `node` 참조와 `_evict`. [엔트리](../../src/core/engine.py) · [자동 제거](../../src/core/memory_engine.py)

[직접 수행 체크](checklist.md#b5-1-e10) · [모의 평가](rehearsal.md#b5-1-e10)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E11

**공식 질의:** O(1) LRU 달성 원리를 “조회(해시) + 갱신(리스트 이동)” 관점에서 설명할 수 있는가?

**핵심 답변** · 해시맵의 평균 O(1) 조회로 노드를 바로 찾고 리스트에서 노드 이동을 O(1)로 처리한다. 해시 충돌·확장 최악 비용은 별도다.

**학습:** 3·4·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e11) · [explanations](explanations.md#b5-1-e11) · [evidence](evidence.md#b5-1-e11) · [reproduction](reproduction.md#b5-1-e11) · [expert-qa](expert-qa.md#b5-1-e11)

**제품 근거** · `HashMap._find`와 `DoublyLinkedList.move_to_front`. [키 탐색](../../src/structures/hash_map.py) · [노드 이동](../../src/structures/linked_list.py)

[직접 수행 체크](checklist.md#b5-1-e11) · [모의 평가](rehearsal.md#b5-1-e11)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E12

**공식 질의:** TTL 관리에 힙을 사용한 이유(가장 빠른 만료를 빠르게 찾는 성질)를 설명할 수 있는가?

**핵심 답변** · 최소 힙의 루트는 가장 이른 만료 시각을 제공한다. peek O(1), push/pop O(log n)으로 만료 우선 처리에 적합하다.

**학습:** 5·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R04 / B5-1-T04; B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e12) · [explanations](explanations.md#b5-1-e12) · [evidence](evidence.md#b5-1-e12) · [reproduction](reproduction.md#b5-1-e12) · [expert-qa](expert-qa.md#b5-1-e12)

**제품 근거** · `MinHeap.peek`과 `Engine._purge`. [최소 힙](../../src/structures/min_heap.py) · [만료 정리](../../src/core/engine.py)

[직접 수행 체크](checklist.md#b5-1-e12) · [모의 평가](rehearsal.md#b5-1-e12)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E13

**공식 질의:** 메모리 초과 시 eviction 흐름을 단계별로 설명할 수 있는가? (used_memory 산정/갱신, LRU 제거, evicted_keys 증가 포함)

**핵심 답변** · SET 전 단일 엔트리 크기가 한도를 초과하는지 확인하고, 성공 저장 후 UTF-8 합계를 갱신한다. 초과하면 LRU부터 제거하고 evicted_keys를 누적한다.

**학습:** 6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R05 / B5-1-T05; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e13) · [explanations](explanations.md#b5-1-e13) · [evidence](evidence.md#b5-1-e13) · [reproduction](reproduction.md#b5-1-e13) · [expert-qa](expert-qa.md#b5-1-e13)

**제품 근거** · `MemoryEngine._set`, `_delete`와 `_evict`. [메모리 엔진](../../src/core/memory_engine.py)

[직접 수행 체크](checklist.md#b5-1-e13) · [모의 평가](rehearsal.md#b5-1-e13)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E14

**공식 질의:** GET 명령어 전체 흐름을 순서대로 설명할 수 있는가? (TTL 확인→삭제 여부→값 반환→LRU 갱신 조건)

**핵심 답변** · GET은 만료 여부 확인→만료 시 삭제 및 nil→존재 시 값 반환과 LRU 갱신 순서다. 없는 키는 순서 갱신 대상이 아니다.

**학습:** 6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R05 / B5-1-T05; B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e14) · [explanations](explanations.md#b5-1-e14) · [evidence](evidence.md#b5-1-e14) · [reproduction](reproduction.md#b5-1-e14) · [expert-qa](expert-qa.md#b5-1-e14)

**제품 근거** · `Engine.execute`의 만료 정리 이후 GET 분기. [문자열 엔진](../../src/core/engine.py)

[직접 수행 체크](checklist.md#b5-1-e14) · [모의 평가](rehearsal.md#b5-1-e14)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E15

**공식 질의:** “만약 LRU 대신 LFU정책을 구현한다면 자료구조를 어떻게 변경해야 하는가?”에 합리적으로 답변할 수 있는가?

**핵심 답변** · LFU는 사용 빈도가 낮은 데이터를 우선 제거한다. 키별 빈도와 빈도별 리스트, 최소 빈도 추적 구조가 대안이다. 동률은 해당 빈도 리스트의 LRU 꼬리, 과거 인기 키는 빈도 감쇠 정책을 검토한다.

**학습:** 3·4·7·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e15) · [explanations](explanations.md#b5-1-e15) · [evidence](evidence.md#b5-1-e15) · [reproduction](reproduction.md#b5-1-e15) · [expert-qa](expert-qa.md#b5-1-e15)

**제품 근거** · 설계 설명형이다. 비교 기준은 현재 `Entry.node`와 `_evict`다. [엔트리](../../src/core/engine.py) · [현재 LRU 정책](../../src/core/memory_engine.py)

[직접 수행 체크](checklist.md#b5-1-e15) · [모의 평가](rehearsal.md#b5-1-e15)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E16

**공식 질의:** “데이터가 10만 건으로 늘어나면 현재 구조에서 병목이 될 수 있는 부분은 어디이며, 어떻게 개선할 수 있는가?”에 답변할 수 있는가?

**핵심 답변** · 10만 건에서는 해시 충돌·재해싱·TTL 집중·메모리·단일 프로세스·입출력(I/O)이 병목 후보이다. 점진적 재해싱과 만료 분산, 데이터 분할(샤딩), 독립 프로세스 병렬화, 일괄 처리·버퍼링·대기열 제한을 검토한다. 키별 순서·전역 한도·통신 비용을 고려하며 엔진 시간과 실제 I/O 왕복 시간을 분리 측정한다. 확장 방안은 미구현 제안이다.

**학습:** 3·4·5·7·8·10·12장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R04 / B5-1-T04; B5-1-R06 / B5-1-T06; B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e16) · [explanations](explanations.md#b5-1-e16) · [evidence](evidence.md#b5-1-e16) · [reproduction](reproduction.md#b5-1-e16) · [expert-qa](expert-qa.md#b5-1-e16)

**제품 근거** · `_resize`, `_purge`와 실제 측정 스크립트. [해시맵](../../src/structures/hash_map.py) · [엔진](../../src/core/engine.py) · [측정 코드](../../benchmarks/measure_engine.py)

[직접 수행 체크](checklist.md#b5-1-e16) · [모의 평가](rehearsal.md#b5-1-e16)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

**확장 근거(제안·미구현):** [10만 건 병목과 샤딩·병렬화·I/O 제한 설계](../design/scaling-100k.md). 기존 실측은 엔진 시간으로 터미널/네트워크 I/O 및 병렬 가속을 측정하지 않았다. 네이토 재평가는 미확인이다.

## B5-1-E17

**공식 질의:** “used_memory에 자료구조 오버헤드까지 포함하는 모델로 바꾸면 무엇이 달라지고, 공정한 비교/채점을 위해 어떤 보정이 필요할지” 설명할 수 있는가?

**핵심 답변** · 자료구조 오버헤드(노드·포인터·버킷·힙 등)를 used_memory에 포함하면 같은 데이터라도 사용량이 커지고, 같은 maxmemory에서 LRU 자동 제거가 더 일찍 일어나거나 단일 항목의 메모리 부족(OOM)이 발생할 수 있다. INFO used_memory 및 evicted_keys 기대값, 남은 키 수(DBSIZE)·GET 결과까지 달라져 현재 공식 채점 테스트가 실패할 수 있다. 예를 들어 키 a, 값 x는 공식 2바이트이고 가정한 오버헤드 8바이트를 포함하면 10바이트여서 maxmemory=6일 때 기존 SET 성공이 OOM으로 바뀐다(8은 설명용 가정이지 실측값이 아니다). 따라서 현재 공식 UTF-8 키·값 합계 규칙과 테스트 기대값은 그대로 유지하고 실제 RSS·오버헤드는 별도 지표로 측정한다. 새 모델을 공식 채점에 적용한다면 포함 항목·단위·측정 입력·Python 버전·플랫폼·시점·빈 프로세스 기준선·중복 참조 처리 기준을 동일하게 정의하고, 한도·INFO 기대값·경계/초과/OOM/제거 테스트 및 채점 기준을 함께 재설정하여 회귀 검증해야 공정하다.

**학습:** 7·10·12장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e17) · [explanations](explanations.md#b5-1-e17) · [evidence](evidence.md#b5-1-e17) · [reproduction](reproduction.md#b5-1-e17) · [expert-qa](expert-qa.md#b5-1-e17)

**제품 근거** · `entry_bytes`와 Linux 최대 RSS 측정. [메모리 엔진](../../src/core/memory_engine.py) · [측정 코드](../../benchmarks/measure_engine.py)

[직접 수행 체크](checklist.md#b5-1-e17) · [모의 평가](rehearsal.md#b5-1-e17)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.
