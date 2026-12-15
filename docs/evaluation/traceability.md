# B5-1 요구사항·평가·검증 추적표

**최신 상태:** [2026-12-16 05:56:45 네이토 결과 및 교안 최신화](curriculum-readiness.md). 이전 사전평가 및 시험 결과는 해당 시점 기록이다.

[공식 요구사항](../mission.md) · [공식 평가 원문](criteria.md). 내부 ID이며 공식 배점이 아니다. 원문 절별 요구사항 묶음이며 세부 조건은 원문 우선. 필수 요구사항은 시험 결과를, 설명형 평가 문항은 코드와 답변 근거를 연결한다. [실행 기록](../progress.md#시험-명령과-결과) · [평가 ID별 결과](../progress.md#평가-id별-근거).

## 필수 요구사항 및 시험 결과

| REQ-ID | 원문 절 | 요구사항 | TEST-ID / 검증 항목 | 코드·증거 | 상태 |
|---|---|---|---|---|---|
| B5-1-R01 | 2, 4.5 | CLI 프로그램 1개·REPL·종료·값 파싱·표준 오류 | B5-1-T01: 10개 명령 통합/exit/quit/오류/따옴표 검증 | [CLI](../../main.py) · [프로세스](../../tests/runtime/test_runtime.py) · [통합](../../tests/integration/test_integration.py) | PASS |
| B5-1-R02 | 4.1.1 | 이중 연결 리스트 6개 메서드 및 O(1) | B5-1-T02: 노드 연결·빈/단일/다수 노드·이동 검증 | [연결 리스트](../../src/structures/linked_list.py) · [단위](../../tests/unit/test_linked_list.py) | PASS |
| B5-1-R03 | 4.1.2 | 해시맵 6개 메서드·직접 해시·체이닝·0.75 초과 2배 | B5-1-T03: 충돌·조회·삭제·부하율 경계·확장 후 조회 | [해시맵](../../src/structures/hash_map.py) · [단위](../../tests/unit/test_hash_map.py) | PASS |
| B5-1-R04 | 4.1.3 | 최소 힙 push/pop/peek/size·heapify·만료 쌍 | B5-1-T04: 힙 순서·동률·빈 힙 시험 | [최소 힙](../../src/structures/min_heap.py) · [단위](../../tests/unit/test_min_heap.py) | PASS |
| B5-1-R05 | 4.2 | String 명령 6종·만료 우선·LRU·TTL 초기화/제거 | B5-1-T05: 정상/없는 키/만료/덮어쓰기/삭제 연계 | [문자열 엔진](../../src/core/engine.py) · [통합](../../tests/integration/test_integration.py) | PASS |
| B5-1-R06 | 4.3 | maxmemory·INFO·UTF-8 합계·LRU·evicted_keys·단일 OOM | B5-1-T06: 0·경계·초과·다국어·거부 및 제거 | [메모리 엔진](../../src/core/memory_engine.py) · [회귀](../../tests/unit/test_memory_engine.py) | PASS |
| B5-1-R07 | 4.4 | EXPIRE/TTL 및 -1/-2·즉시 만료·힙·LRU 엣지 | B5-1-T07: 만료 시각·누락·재설정·DEL·지연 삭제 검증 | [TTL 엔진](../../src/core/ttl_engine.py) · [회귀](../../tests/unit/test_ttl_engine.py) · [실제 TTL](../../tests/runtime/test_runtime.py) | PASS |
| B5-1-R08 | 6~7 | Python 3.8+·제한 자료형 금지·모듈 분리·주석·범위 | B5-1-T08: 버전·소스 정적 검토·필수/선택 범위 확인 | [버전·제약 시험](../progress.md#시험-명령과-결과) | PASS |

## 평가 문항별 추적 (원문 순서)

| EVAL-ID | 공식 평가 문항 | 관련 REQ / TEST | 답변·시연·증거 | 학습 장 / 준비 상태 | 시험 상태 |
|---|---|---|---|---|---|
| B5-1-E01 | String 타입 기본 동작: SET, GET, DEL, EXISTS, DBSIZE, KEYS 명령어가 모두 정상 동작하는가? | B5-1-R05 / B5-1-T05 | [answers](answers.md#b5-1-e01) · [evidence](evidence.md#b5-1-e01) · [reproduction](reproduction.md#b5-1-e01) | 6·9·10장 / 기능 VERIFIED | PASS |
| B5-1-E02 | LRU 자동 제거: maxmemory 설정 후 제한 초과 시 가장 오래된 키가 자동 제거되는가? | B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e02) · [evidence](evidence.md#b5-1-e02) · [reproduction](reproduction.md#b5-1-e02) | 3·4·7·10장 / 기능 VERIFIED | PASS |
| B5-1-E03 | 메모리 정보 확인: INFO memory에서 used_memory/maxmemory/evicted_keys가 규칙에 맞게 출력되는가? | B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e03) · [evidence](evidence.md#b5-1-e03) · [reproduction](reproduction.md#b5-1-e03) | 7장 / 기능 VERIFIED | PASS |
| B5-1-E04 | TTL 관리: EXPIRE/TTL 규칙이 동작하며 만료된 키가 적절히 제거되는가? | B5-1-R07 / B5-1-T07 | [answers](answers.md#b5-1-e04) · [evidence](evidence.md#b5-1-e04) · [reproduction](reproduction.md#b5-1-e04) | 5·8·10장 / 기능 VERIFIED | PASS |
| B5-1-E05 | 에러 처리: 잘못된 명령/인자/정수 오류/OOM이 표준 형식으로 출력되는가? | B5-1-R01 / B5-1-T01; B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e05) · [evidence](evidence.md#b5-1-e05) · [reproduction](reproduction.md#b5-1-e05) | 7·9·10장 / 기능 VERIFIED | PASS |
| B5-1-E06 | 이중 연결 리스트의 노드 구조(prev, next, data)와 핵심 메서드들이 O(1)로 동작하도록 어떻게 구성했는지 설명할 수 있는가? | B5-1-R02 / B5-1-T02 | [answers](answers.md#b5-1-e06) · [evidence](evidence.md#b5-1-e06) · [reproduction](reproduction.md#b5-1-e06) | 3장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E07 | 해시맵에서 직접 설계한 해시 함수가 어떤 입력을 받아 어떤 과정을 거쳐 인덱스를 만드는지 설명할 수 있는가? | B5-1-R03 / B5-1-T03 | [answers](answers.md#b5-1-e07) · [evidence](evidence.md#b5-1-e07) · [reproduction](reproduction.md#b5-1-e07) | 4장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E08 | 충돌 해결을 체이닝 방식으로 어떻게 구현했는지(버킷 내부 구조 선택 포함) 설명할 수 있는가? | B5-1-R03 / B5-1-T03 | [answers](answers.md#b5-1-e08) · [evidence](evidence.md#b5-1-e08) · [reproduction](reproduction.md#b5-1-e08) | 3·4장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E09 | 로드 팩터 0.75 초과 시 “버킷 2배 확장”을 어떤 절차로 수행하는지 설명할 수 있는가? | B5-1-R03 / B5-1-T03 | [answers](answers.md#b5-1-e09) · [evidence](evidence.md#b5-1-e09) · [reproduction](reproduction.md#b5-1-e09) | 4장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E10 | LRU 구현에서 “해시맵 + 이중 연결 리스트”가 각각 어떤 역할을 하고, 왜 둘 다 필요한지 설명할 수 있는가? | B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e10) · [evidence](evidence.md#b5-1-e10) · [reproduction](reproduction.md#b5-1-e10) | 3·4·7장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E11 | O(1) LRU 달성 원리를 “조회(해시) + 갱신(리스트 이동)” 관점에서 설명할 수 있는가? | B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e11) · [evidence](evidence.md#b5-1-e11) · [reproduction](reproduction.md#b5-1-e11) | 3·4·7장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E12 | TTL 관리에 힙을 사용한 이유(가장 빠른 만료를 빠르게 찾는 성질)를 설명할 수 있는가? | B5-1-R04 / B5-1-T04; B5-1-R07 / B5-1-T07 | [answers](answers.md#b5-1-e12) · [evidence](evidence.md#b5-1-e12) · [reproduction](reproduction.md#b5-1-e12) | 5·8장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E13 | 메모리 초과 시 eviction 흐름을 단계별로 설명할 수 있는가? (used_memory 산정/갱신, LRU 제거, evicted_keys 증가 포함) | B5-1-R05 / B5-1-T05; B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e13) · [evidence](evidence.md#b5-1-e13) · [reproduction](reproduction.md#b5-1-e13) | 6·7·8장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E14 | GET 명령어 전체 흐름을 순서대로 설명할 수 있는가? (TTL 확인→삭제 여부→값 반환→LRU 갱신 조건) | B5-1-R05 / B5-1-T05; B5-1-R07 / B5-1-T07 | [answers](answers.md#b5-1-e14) · [evidence](evidence.md#b5-1-e14) · [reproduction](reproduction.md#b5-1-e14) | 6·7·8장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E15 | “만약 LRU 대신 LFU정책을 구현한다면 자료구조를 어떻게 변경해야 하는가?”에 합리적으로 답변할 수 있는가? | B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e15) · [evidence](evidence.md#b5-1-e15) · [reproduction](reproduction.md#b5-1-e15) | 3·4·7·11장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E16 | “데이터가 10만 건으로 늘어나면 현재 구조에서 병목이 될 수 있는 부분은 어디이며, 어떻게 개선할 수 있는가?”에 답변할 수 있는가? | B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R04 / B5-1-T04; B5-1-R06 / B5-1-T06; B5-1-R07 / B5-1-T07 | [answers](answers.md#b5-1-e16) · [evidence](evidence.md#b5-1-e16) · [reproduction](reproduction.md#b5-1-e16) | 3·4·5·7·8·10장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |
| B5-1-E17 | “used_memory에 자료구조 오버헤드까지 포함하는 모델로 바꾸면 무엇이 달라지고, 공정한 비교/채점을 위해 어떤 보정이 필요할지” 설명할 수 있는가? | B5-1-R06 / B5-1-T06 | [answers](answers.md#b5-1-e17) · [evidence](evidence.md#b5-1-e17) · [reproduction](reproduction.md#b5-1-e17) | 7·10장 / 기술 근거 연결 | 학습자 설명 NOT_VERIFIED |

E16과 E17의 설명은 [문항별 답변](answers.md#b5-1-e16), [제10장](../chapters/10-integration-and-performance.md), [제12장](../chapters/12-deliverables-and-technical-explanation.md)에 직접 연결한다. 샤딩·병렬화·I/O 개선은 미구현 제안이며 오버헤드 포함 모델은 INFO·LRU/OOM·채점 기대값을 변경하므로 새 기준이 필요하다. 공식 평가 규칙과 제품 구현은 유지한다.

## 선택 과제와 검증 기록

§5 동적 배열·스택/큐/덱·이진 트리·BST·Pub/Sub는 선택. LFU·10만 건·오버헤드 질문은 평가 설명 대상이며 신규 필수 구현이 아니다. 성능 측정은 입력 크기와 측정 조건을 기록한다. 실행 및 측정 증거는 [실행 기록](../progress.md#시험-명령과-결과)에 있다.

## 구조 개선 기준의 연결 지도 (공식 문항 변경 없음)

| 요구사항 | 현재 핵심 설계 | 발표·설명에서 연결할 부분 |
|---|---|---|
| R01 | [명령 명세](../design/command-spec.md), [처리 흐름](../design/command-flow.md) | [시연](../presentation/demo.md) |
| R02 | [자료구조](../design/data-structures.md), [클래스 관계](../design/class-design.md) | [슬라이드 2~3](../presentation/slides.md) |
| R03 | [알고리즘](../design/algorithms.md), [복잡도](../design/complexity.md) | [기술 설명](explanations.md#b5-1-e07) |
| R04 | [자료구조](../design/data-structures.md), [만료 흐름](../design/command-flow.md) | [E12 답변](answers.md#b5-1-e12) |
| R05 | [명령 흐름](../design/command-flow.md), [객체 모델](../design/data-model.md) | [E14 답변](answers.md#b5-1-e14) |
| R06 | [정합성](../design/invariants.md), [성능](../evidence/verification.md) | [E13 답변](answers.md#b5-1-e13) |
| R07 | [정합성](../design/invariants.md), [TTL 알고리즘](../design/algorithms.md) | [E04 재현](reproduction.md#b5-1-e04) |
| R08 | [모듈 책임](../design/module-design.md), [개선 검증 기록](../evidence/verification.md) | [전문가 질문](expert-qa.md) |

기존 E01~E17의 원문·답변·실습 연결은 위 표와 기존 문항별 추적표를 함께 사용한다. 기존 성과는 과거 기록으로 보존하고 신규 72개 시험은 [구조 개선 검증](../evidence/verification.md)을 인용한다. 학습자 직접 설명은 계속 NOT_VERIFIED.

## 네이토 사전평가 후 추가 보완

사용자 제공 2026-12-16 05:41:52 사전평가는 16/17 PASS(94%), E16 FAIL이었다. 공식 문구와 요구사항은 변경하지 않았다. [17문항·NP01~NP10 추적](nato-preassessment-20261216.md) · [E16 확장 답변](answers.md#b5-1-e16) · [상세 설계](../design/scaling-100k.md) · [연속 제거 신규 시험](../../tests/integration/test_nato_review.py). 재평가 미확인.
