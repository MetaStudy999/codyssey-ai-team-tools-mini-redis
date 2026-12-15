# B5-1 평가 근거

[실행 기록](../progress.md#시험-명령과-결과)에 환경·명령·실제 결과·커밋이 있다. E01~E05는 기능 PASS이며, E06~E17은 기술 근거와 설명 답변을 연결했다. 학습자 설명은 NOT_VERIFIED다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md).

## B5-1-E01

**공식 질의:** String 타입 기본 동작: SET, GET, DEL, EXISTS, DBSIZE, KEYS 명령어가 모두 정상 동작하는가?

**확보 대상:** 6개 명령 구현 위치·CLI 출력·키 개수 및 없는 키 시험

**원문/시험:** B5-1-R05 / B5-1-T05. [engine.py](../../src/core/engine.py) · [memory_engine.py](../../src/core/memory_engine.py) · [test_integration.py](../../tests/integration/test_integration.py) · [실제 CLI 한 세션](../../tests/runtime/test_runtime.py).

## B5-1-E02

**공식 질의:** LRU 자동 제거: maxmemory 설정 후 제한 초과 시 가장 오래된 키가 자동 제거되는가?

**확보 대상:** LRU 노드 순서·제거 코드·maxmemory 변경 및 키 목록

**원문/시험:** B5-1-R06 / B5-1-T06. [memory_engine.py](../../src/core/memory_engine.py) · [linked_list.py](../../src/structures/linked_list.py) · [test_memory_engine.py](../../tests/unit/test_memory_engine.py).

## B5-1-E03

**공식 질의:** 메모리 정보 확인: INFO memory에서 used_memory/maxmemory/evicted_keys가 규칙에 맞게 출력되는가?

**확보 대상:** 메모리 계산 코드·INFO 출력·UTF-8 바이트 계산

**원문/시험:** B5-1-R06 / B5-1-T06. [memory_engine.py](../../src/core/memory_engine.py) · [test_memory_engine.py](../../tests/unit/test_memory_engine.py).

## B5-1-E04

**공식 질의:** TTL 관리: EXPIRE/TTL 규칙이 동작하며 만료된 키가 적절히 제거되는가?

**확보 대상:** 최소 힙·만료 처리 코드·시간별 TTL/GET 출력

**원문/시험:** B5-1-R07 / B5-1-T07. [ttl_engine.py](../../src/core/ttl_engine.py) · [engine.py](../../src/core/engine.py) · [test_ttl_engine.py](../../tests/unit/test_ttl_engine.py).

## B5-1-E05

**공식 질의:** 에러 처리: 잘못된 명령/인자/정수 오류/OOM이 표준 형식으로 출력되는가?

**확보 대상:** 명령 파서·오류 분기·오류 문자열 및 이후 정상 명령

**원문/시험:** B5-1-R01 / B5-1-T01; B5-1-R06 / B5-1-T06. [main.py](../../main.py) · [engine.py](../../src/core/engine.py) · [memory_engine.py](../../src/core/memory_engine.py) · [test_repl.py](../../tests/runtime/test_repl.py).

## B5-1-E06

**공식 질의:** 이중 연결 리스트의 노드 구조(prev, next, data)와 핵심 메서드들이 O(1)로 동작하도록 어떻게 구성했는지 설명할 수 있는가?

**확보 대상:** 노드 클래스 및 6개 메서드·연결 상태 시험

**원문/시험:** B5-1-R02 / B5-1-T02. [linked_list.py](../../src/structures/linked_list.py) · [test_linked_list.py](../../tests/unit/test_linked_list.py).

## B5-1-E07

**공식 질의:** 해시맵에서 직접 설계한 해시 함수가 어떤 입력을 받아 어떤 과정을 거쳐 인덱스를 만드는지 설명할 수 있는가?

**확보 대상:** 해시 함수 코드·입력별 인덱스·분포

**원문/시험:** B5-1-R03 / B5-1-T03. [hash_map.py](../../src/structures/hash_map.py) · [test_hash_map.py](../../tests/unit/test_hash_map.py).

## B5-1-E08

**공식 질의:** 충돌 해결을 체이닝 방식으로 어떻게 구현했는지(버킷 내부 구조 선택 포함) 설명할 수 있는가?

**확보 대상:** 충돌 처리 코드·같은 버킷 내 키별 값·삭제 결과

**원문/시험:** B5-1-R03 / B5-1-T03. [hash_map.py](../../src/structures/hash_map.py) · [test_hash_map.py](../../tests/unit/test_hash_map.py).

## B5-1-E09

**공식 질의:** 로드 팩터 0.75 초과 시 “버킷 2배 확장”을 어떤 절차로 수행하는지 설명할 수 있는가?

**확보 대상:** 확장 조건·재해싱 코드·이전/이후 용량·키 보존

**원문/시험:** B5-1-R03 / B5-1-T03. [hash_map.py](../../src/structures/hash_map.py) · [test_hash_map.py](../../tests/unit/test_hash_map.py).

## B5-1-E10

**공식 질의:** LRU 구현에서 “해시맵 + 이중 연결 리스트”가 각각 어떤 역할을 하고, 왜 둘 다 필요한지 설명할 수 있는가?

**확보 대상:** 엔진·맵 엔트리와 리스트 노드 연결·LRU 순서

**원문/시험:** B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06. [engine.py](../../src/core/engine.py) · [memory_engine.py](../../src/core/memory_engine.py) · [test_memory_engine.py](../../tests/unit/test_memory_engine.py).

## B5-1-E11

**공식 질의:** O(1) LRU 달성 원리를 “조회(해시) + 갱신(리스트 이동)” 관점에서 설명할 수 있는가?

**확보 대상:** 참조 연결 코드·노드 이동 연산 수·충돌 시 분석

**원문/시험:** B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06. [hash_map.py](../../src/structures/hash_map.py) · [linked_list.py](../../src/structures/linked_list.py) · [test_linked_list.py](../../tests/unit/test_linked_list.py).

## B5-1-E12

**공식 질의:** TTL 관리에 힙을 사용한 이유(가장 빠른 만료를 빠르게 찾는 성질)를 설명할 수 있는가?

**확보 대상:** 힙 push/pop/peek·만료 스케줄·지연 삭제 검증

**원문/시험:** B5-1-R04 / B5-1-T04; B5-1-R07 / B5-1-T07. [min_heap.py](../../src/structures/min_heap.py) · [engine.py](../../src/core/engine.py) · [ttl_engine.py](../../src/core/ttl_engine.py) · [test_min_heap.py](../../tests/unit/test_min_heap.py).

## B5-1-E13

**공식 질의:** 메모리 초과 시 eviction 흐름을 단계별로 설명할 수 있는가? (used_memory 산정/갱신, LRU 제거, evicted_keys 증가 포함)

**확보 대상:** 저장·메모리 갱신·LRU 제거 코드와 INFO 전후 수치

**원문/시험:** B5-1-R05 / B5-1-T05; B5-1-R06 / B5-1-T06. [memory_engine.py](../../src/core/memory_engine.py) · [test_memory_engine.py](../../tests/unit/test_memory_engine.py).

## B5-1-E14

**공식 질의:** GET 명령어 전체 흐름을 순서대로 설명할 수 있는가? (TTL 확인→삭제 여부→값 반환→LRU 갱신 조건)

**확보 대상:** GET 분기·TTL 삭제·LRU 순서 및 메모리 갱신

**원문/시험:** B5-1-R05 / B5-1-T05; B5-1-R07 / B5-1-T07. [engine.py](../../src/core/engine.py) · [memory_engine.py](../../src/core/memory_engine.py) · [test_ttl_engine.py](../../tests/unit/test_ttl_engine.py).

## B5-1-E15

**공식 질의:** “만약 LRU 대신 LFU정책을 구현한다면 자료구조를 어떻게 변경해야 하는가?”에 합리적으로 답변할 수 있는가?

**확보 대상:** LRU 실제 설계와 LFU 제안 비교표

**원문/시험:** B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R06 / B5-1-T06. [hash_map.py](../../src/structures/hash_map.py) · [linked_list.py](../../src/structures/linked_list.py) · [LFU 설계 답변](answers.md#b5-1-e15).

## B5-1-E16

**공식 질의:** “데이터가 10만 건으로 늘어나면 현재 구조에서 병목이 될 수 있는 부분은 어디이며, 어떻게 개선할 수 있는가?”에 답변할 수 있는가?

**최신 실측:** 10만 건을 세 차례 독립 프로세스로 측정한 SET/GET/TTL 정리 평균은 1.085047/0.703427/0.697376초이다. 최장 체인은 3이다. EXPIRE 10,000회 반복에서 만료 전 힙 기록의 누적과 만료 후 배열 용량이 유지되는 현상도 관측했다. 파싱과 재해싱의 개별 소요 시간은 미측정이다. 실제 CLI 및 네트워크 I/O, 샤딩·병렬 가속은 측정하지 않았다. [확장 설계와 검증 계획](../design/scaling-100k.md)은 제안이다. [최신 검증·원본](../evidence/evaluation-readiness.md).

**병목별 설명:** 10만 건에서는 해시 충돌·재해싱·TTL 집중·메모리·단일 프로세스·입출력(I/O)이 병목 후보이다. 점진적 재해싱과 만료 분산, 데이터 분할(샤딩), 독립 프로세스 병렬화, 일괄 처리·버퍼링·대기열 제한을 검토한다. 키별 순서·전역 한도·통신 비용을 고려하며 엔진 시간과 실제 I/O 왕복 시간을 분리 측정한다. 확장 방안은 미구현 제안이다. [제10장](../chapters/10-integration-and-performance.md).

**원문/시험:** B5-1-R02 / B5-1-T02; B5-1-R03 / B5-1-T03; B5-1-R04 / B5-1-T04; B5-1-R06 / B5-1-T06; B5-1-R07 / B5-1-T07. [hash_map.py](../../src/structures/hash_map.py) · [engine.py](../../src/core/engine.py) · [기존 SET/GET 측정](../progress.md#1만10만-건-측정) · [충돌 분포와 만료 측정](../progress.md#10만-건-충돌-분포와-만료-처리).

## B5-1-E17

**공식 질의:** “used_memory에 자료구조 오버헤드까지 포함하는 모델로 바꾸면 무엇이 달라지고, 공정한 비교/채점을 위해 어떤 보정이 필요할지” 설명할 수 있는가?

**최신 실측:** Python 3.12.16의 입력별 세 차례 별도 프로세스에서 빈 엔진의 최대 RSS 평균은 11,349.33 KiB, 10만 건을 채운 엔진은 40,393.33 KiB였다. 공식 논리 바이트는 각각 0과 688,890이었다. RSS에는 런타임 및 할당 비용이 포함되므로 개별 객체 비용을 추정할 때는 별도 측정이 필요하다. [최신 원본](../evidence/evaluation-readiness.md).

**채점 영향(가정 예시, 실측 아님):** 자료구조 오버헤드(노드·포인터·버킷·힙 등)를 used_memory에 포함하면 같은 데이터라도 사용량이 커지고, 같은 maxmemory에서 LRU 자동 제거가 더 일찍 일어나거나 단일 항목의 메모리 부족(OOM)이 발생할 수 있다. INFO used_memory 및 evicted_keys 기대값, 남은 키 수(DBSIZE)·GET 결과까지 달라져 현재 공식 채점 테스트가 실패할 수 있다. 예를 들어 키 a, 값 x는 공식 2바이트이고 가정한 오버헤드 8바이트를 포함하면 10바이트여서 maxmemory=6일 때 기존 SET 성공이 OOM으로 바뀐다(8은 설명용 가정이지 실측값이 아니다). 따라서 현재 공식 UTF-8 키·값 합계 규칙과 테스트 기대값은 그대로 유지하고 실제 RSS·오버헤드는 별도 지표로 측정한다. 새 모델을 공식 채점에 적용한다면 포함 항목·단위·측정 입력·Python 버전·플랫폼·시점·빈 프로세스 기준선·중복 참조 처리 기준을 동일하게 정의하고, 한도·INFO 기대값·경계/초과/OOM/제거 테스트 및 채점 기준을 함께 재설정하여 회귀 검증해야 공정하다. [제12장](../chapters/12-deliverables-and-technical-explanation.md).

**원문/시험:** B5-1-R06 / B5-1-T06. [memory_engine.py](../../src/core/memory_engine.py) · [최대 RSS 대조](../progress.md#10만-건-충돌-분포와-만료-처리).

### 개선 브랜치 추가 근거
기존 문항별 근거 및 관측 환경은 보존한다. 새 코드 경로와 72개 회귀/정합성 시험, 입력 크기별 성능 데이터는 [구조 개선 검증](../evidence/verification.md), 설계 흐름과 이유는 [통합 설계](../design/README.md)에서 확인한다. 정식 평가 및 사용자 수행은 미확인이다.
