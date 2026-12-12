# B5-1 실전 평가 현장 안내

공식 ID로 검색하여 핵심 답변 → 기술 설명 → 근거 → 재현 → 심화 순으로 확인한다. 실제 근거 없는 항목은 미검증이라고 답한다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [실행 기록](../progress.md#시험-명령과-결과).

## 사전 점검

Python 3.8 이상, 구현 진입점 및 현재 커밋 확인 후 새 테스트 세션과 가상 데이터를 사용한다. dict/set/collections 금지 범위는 원문 기준으로 점검한다. 저장소 루트에서 `python3 -B main.py`로 실행한다.
코드/증거 검색 10초, 재현 시작 30초는 자체 훈련 목표이다. TTL 대기 및 성능 측정은 별도 시간 관리. 실패 시 입력과 로그 보존, 새 세션으로 복구한다. 실제 확보한 대체 캡처만 사용한다.

[체크리스트](checklist.md) · [모의 평가](rehearsal.md)

## B5-1-E01

**공식 질의:** String 타입 기본 동작: SET, GET, DEL, EXISTS, DBSIZE, KEYS 명령어가 모두 정상 동작하는가?

**핵심 답변 초안:** SET은 저장, GET은 조회, DEL은 삭제, EXISTS는 존재 확인, DBSIZE는 키 수, KEYS는 전체 키를 반환한다. 만료 키는 먼저 정리한다.

**학습:** 6·9·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R05 / B5-1-T05

[answers](answers.md#b5-1-e01) · [explanations](explanations.md#b5-1-e01) · [evidence](evidence.md#b5-1-e01) · [reproduction](reproduction.md#b5-1-e01) · [expert-qa](expert-qa.md#b5-1-e01)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E02

**공식 질의:** LRU 자동 제거: maxmemory 설정 후 제한 초과 시 가장 오래된 키가 자동 제거되는가?

**핵심 답변 초안:** 메모리 제한 초과 시 가장 오래 사용하지 않은 키를 먼저 제거한다. 성공한 SET/GET에서 최근 사용 순서를 갱신한다.

**학습:** 3·4·7·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e02) · [explanations](explanations.md#b5-1-e02) · [evidence](evidence.md#b5-1-e02) · [reproduction](reproduction.md#b5-1-e02) · [expert-qa](expert-qa.md#b5-1-e02)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E03

**공식 질의:** 메모리 정보 확인: INFO memory에서 used_memory/maxmemory/evicted_keys가 규칙에 맞게 출력되는가?

**핵심 답변 초안:** used_memory는 모든 키·값의 UTF-8 바이트 합, maxmemory는 한도, evicted_keys는 자동 제거 누적 수다. 자료구조 오버헤드는 제외한다.

**학습:** 7장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e03) · [explanations](explanations.md#b5-1-e03) · [evidence](evidence.md#b5-1-e03) · [reproduction](reproduction.md#b5-1-e03) · [expert-qa](expert-qa.md#b5-1-e03)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E04

**공식 질의:** TTL 관리: EXPIRE/TTL 규칙이 동작하며 만료된 키가 적절히 제거되는가?

**핵심 답변 초안:** EXPIRE는 만료 시각을 설정하고 TTL은 남은 초·-1(만료 없음)·-2(없는 키)를 반환한다. 만료 키는 없는 키로 취급한다.

**학습:** 5·8·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e04) · [explanations](explanations.md#b5-1-e04) · [evidence](evidence.md#b5-1-e04) · [reproduction](reproduction.md#b5-1-e04) · [expert-qa](expert-qa.md#b5-1-e04)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E05

**공식 질의:** 에러 처리: 잘못된 명령/인자/정수 오류/OOM이 표준 형식으로 출력되는가?

**핵심 답변 초안:** 잘못된 명령·인자 수·정수 오류·단일 엔트리 OOM을 표준 오류 형식으로 처리하고 REPL을 유지한다.

**학습:** 7·9·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R01 / B5-1-T01; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e05) · [explanations](explanations.md#b5-1-e05) · [evidence](evidence.md#b5-1-e05) · [reproduction](reproduction.md#b5-1-e05) · [expert-qa](expert-qa.md#b5-1-e05)

**상태:** 기능 시험 PASS. 학습자 재현 NOT_VERIFIED.

## B5-1-E06

**공식 질의:** 이중 연결 리스트의 노드 구조(prev, next, data)와 핵심 메서드들이 O(1)로 동작하도록 어떻게 구성했는지 설명할 수 있는가?

**핵심 답변 초안:** 노드는 prev/next/data를 가진다. 머리·꼬리 및 노드 참조를 유지하면 노드 위치를 이미 아는 삽입·삭제·이동은 포인터 몇 개를 바꾸므로 O(1)이다.

**학습:** 3장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02

[answers](answers.md#b5-1-e06) · [explanations](explanations.md#b5-1-e06) · [evidence](evidence.md#b5-1-e06) · [reproduction](reproduction.md#b5-1-e06) · [expert-qa](expert-qa.md#b5-1-e06)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E07

**공식 질의:** 해시맵에서 직접 설계한 해시 함수가 어떤 입력을 받아 어떤 과정을 거쳐 인덱스를 만드는지 설명할 수 있는가?

**핵심 답변 초안:** 직접 설계한 해시 함수는 문자열을 정수로 변환하고 버킷 수로 나눈 나머지 등으로 인덱스를 만든다. 구체적 함수는 실제 구현 후 설명한다.

**학습:** 4장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R03 / B5-1-T03

[answers](answers.md#b5-1-e07) · [explanations](explanations.md#b5-1-e07) · [evidence](evidence.md#b5-1-e07) · [reproduction](reproduction.md#b5-1-e07) · [expert-qa](expert-qa.md#b5-1-e07)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E08

**공식 질의:** 충돌 해결을 체이닝 방식으로 어떻게 구현했는지(버킷 내부 구조 선택 포함) 설명할 수 있는가?

**핵심 답변 초안:** 체이닝은 같은 인덱스의 서로 다른 키를 버킷 내부 연결 구조에 함께 보관하고 키를 비교한다. 리스트 재사용은 선택할 수 있다.

**학습:** 3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R03 / B5-1-T03

[answers](answers.md#b5-1-e08) · [explanations](explanations.md#b5-1-e08) · [evidence](evidence.md#b5-1-e08) · [reproduction](reproduction.md#b5-1-e08) · [expert-qa](expert-qa.md#b5-1-e08)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E09

**공식 질의:** 로드 팩터 0.75 초과 시 “버킷 2배 확장”을 어떤 절차로 수행하는지 설명할 수 있는가?

**핵심 답변 초안:** 부하율은 저장 키 수/버킷 수이다. 0.75 초과 시 버킷을 두 배 확장하고 새 크기에 맞춰 기존 키를 다시 배치한다.

**학습:** 4장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R03 / B5-1-T03

[answers](answers.md#b5-1-e09) · [explanations](explanations.md#b5-1-e09) · [evidence](evidence.md#b5-1-e09) · [reproduction](reproduction.md#b5-1-e09) · [expert-qa](expert-qa.md#b5-1-e09)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E10

**공식 질의:** LRU 구현에서 “해시맵 + 이중 연결 리스트”가 각각 어떤 역할을 하고, 왜 둘 다 필요한지 설명할 수 있는가?

**핵심 답변 초안:** 해시맵은 키→값/노드의 빠른 참조를 제공하고 이중 연결 리스트는 최근 사용 순서를 저장한다. 서로 결합해 조회와 순서 갱신을 효율화한다.

**학습:** 3·4·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e10) · [explanations](explanations.md#b5-1-e10) · [evidence](evidence.md#b5-1-e10) · [reproduction](reproduction.md#b5-1-e10) · [expert-qa](expert-qa.md#b5-1-e10)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E11

**공식 질의:** O(1) LRU 달성 원리를 “조회(해시) + 갱신(리스트 이동)” 관점에서 설명할 수 있는가?

**핵심 답변 초안:** 해시맵의 평균 O(1) 조회로 노드를 바로 찾고 리스트에서 노드 이동을 O(1)로 처리한다. 해시 충돌·확장 최악 비용은 별도다.

**학습:** 3·4·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e11) · [explanations](explanations.md#b5-1-e11) · [evidence](evidence.md#b5-1-e11) · [reproduction](reproduction.md#b5-1-e11) · [expert-qa](expert-qa.md#b5-1-e11)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E12

**공식 질의:** TTL 관리에 힙을 사용한 이유(가장 빠른 만료를 빠르게 찾는 성질)를 설명할 수 있는가?

**핵심 답변 초안:** 최소 힙의 루트는 가장 이른 만료 시각을 제공한다. peek O(1), push/pop O(log n)으로 만료 우선 처리에 적합하다.

**학습:** 5·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R04 / B5-1-T04; B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e12) · [explanations](explanations.md#b5-1-e12) · [evidence](evidence.md#b5-1-e12) · [reproduction](reproduction.md#b5-1-e12) · [expert-qa](expert-qa.md#b5-1-e12)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E13

**공식 질의:** 메모리 초과 시 eviction 흐름을 단계별로 설명할 수 있는가? (used_memory 산정/갱신, LRU 제거, evicted_keys 증가 포함)

**핵심 답변 초안:** SET 전 단일 엔트리 크기가 한도를 초과하는지 확인하고, 성공 저장 후 UTF-8 합계를 갱신한다. 초과하면 LRU부터 제거하고 evicted_keys를 누적한다.

**학습:** 6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R05 / B5-1-T05; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e13) · [explanations](explanations.md#b5-1-e13) · [evidence](evidence.md#b5-1-e13) · [reproduction](reproduction.md#b5-1-e13) · [expert-qa](expert-qa.md#b5-1-e13)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E14

**공식 질의:** GET 명령어 전체 흐름을 순서대로 설명할 수 있는가? (TTL 확인→삭제 여부→값 반환→LRU 갱신 조건)

**핵심 답변 초안:** GET은 만료 여부 확인→만료 시 삭제 및 nil→존재 시 값 반환과 LRU 갱신 순서다. 없는 키는 순서 갱신 대상이 아니다.

**학습:** 6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R05 / B5-1-T05; B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e14) · [explanations](explanations.md#b5-1-e14) · [evidence](evidence.md#b5-1-e14) · [reproduction](reproduction.md#b5-1-e14) · [expert-qa](expert-qa.md#b5-1-e14)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E15

**공식 질의:** “만약 LRU 대신 LFU정책을 구현한다면 자료구조를 어떻게 변경해야 하는가?”에 합리적으로 답변할 수 있는가?

**핵심 답변 초안:** LFU는 사용 빈도가 낮은 데이터를 우선 제거한다. 키별 빈도와 빈도별 리스트, 최소 빈도 추적 구조가 대안이다. 동률 정책도 필요하다.

**학습:** 3·4·7·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e15) · [explanations](explanations.md#b5-1-e15) · [evidence](evidence.md#b5-1-e15) · [reproduction](reproduction.md#b5-1-e15) · [expert-qa](expert-qa.md#b5-1-e15)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E16

**공식 질의:** “데이터가 10만 건으로 늘어나면 현재 구조에서 병목이 될 수 있는 부분은 어디이며, 어떻게 개선할 수 있는가?”에 답변할 수 있는가?

**핵심 답변 초안:** 10만 건에서는 충돌, 재해싱, 힙의 오래된 항목, 메모리 오버헤드가 병목 후보이다. 입력 분포와 접근 패턴에 따라 실제 측정한다.

**학습:** 3·4·5·7·8·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R04 / B5-1-T04; B5-1-R06 / B5-1-T06; B5-1-R07 / B5-1-T07

[answers](answers.md#b5-1-e16) · [explanations](explanations.md#b5-1-e16) · [evidence](evidence.md#b5-1-e16) · [reproduction](reproduction.md#b5-1-e16) · [expert-qa](expert-qa.md#b5-1-e16)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.

## B5-1-E17

**공식 질의:** “used_memory에 자료구조 오버헤드까지 포함하는 모델로 바꾸면 무엇이 달라지고, 공정한 비교/채점을 위해 어떤 보정이 필요할지” 설명할 수 있는가?

**핵심 답변 초안:** 오버헤드를 포함하면 노드·포인터·버킷·힙 등 비용까지 고려하게 된다. 언어·객체·측정 기준에 따라 달라져 동일 모델로 보정해야 한다.

**학습:** 7·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-1-R06 / B5-1-T06

[answers](answers.md#b5-1-e17) · [explanations](explanations.md#b5-1-e17) · [evidence](evidence.md#b5-1-e17) · [reproduction](reproduction.md#b5-1-e17) · [expert-qa](expert-qa.md#b5-1-e17)

**상태:** 기술 근거 연결. 학습자 직접 설명 NOT_VERIFIED.
