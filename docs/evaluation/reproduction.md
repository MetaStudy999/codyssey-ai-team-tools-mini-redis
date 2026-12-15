# B5-1 평가 재현 절차

아래 명령은 학습자 직접 재현용이다. 셸 명령은 저장소 루트에서 실행하고, Mini Redis 명령은 `mini-redis>`에 입력한다. 실험마다 새 제품 세션을 열고 `quit`으로 종료한다. 동일한 단위 시험 파일은 한 번 실행하고 관련 문항에서 그 결과를 함께 사용한다.

기존 기술 검증과 여기서 기록할 학습자 직접 재현은 각각 확인한다. [기존 실행 기록](../progress.md#단계-07-시험과-측정) · [평가 현장 안내](EVALUATION_GUIDE.md)

## B5-1-E01

**공식 질의:** String 타입 기본 동작: SET, GET, DEL, EXISTS, DBSIZE, KEYS 명령어가 모두 정상 동작하는가?

**재현** · `python3 -B -X utf8 main.py`에서 `SET a x` → `GET a` → `EXISTS a` → `DBSIZE` → `KEYS` → `DEL a` → `GET a` → `EXISTS a`.

**확인** · `OK`, `"x"`, 1, 1, `"a"`, 1, `(nil)`, 0을 차례로 확인한다. [실행 시연](../presentation/demo.md#필수-명령-10종-시연)

## B5-1-E02

**공식 질의:** LRU 자동 제거: maxmemory 설정 후 제한 초과 시 가장 오래된 키가 자동 제거되는가?

**재현** · `python3 -B -X utf8 main.py`로 [시연 1~10번](../presentation/demo.md#필수-명령-10종-시연)을 입력한다.

**확인** · `GET a` 직후 `SET c y`에서 b가 제거된다. `EXISTS b`는 0, `evicted_keys`는 1이다.

## B5-1-E03

**공식 질의:** 메모리 정보 확인: INFO memory에서 used_memory/maxmemory/evicted_keys가 규칙에 맞게 출력되는가?

**재현** · `python3 -B -X utf8 main.py`에서 `SET 한 값` → `INFO memory` → `DEL 한` → `INFO memory`를 실행한다.

**확인** · 키와 값 각각 3바이트를 설명한다. `used_memory`가 6에서 0으로 바뀌고 `maxmemory`와 `evicted_keys`는 0이다.

## B5-1-E04

**공식 질의:** TTL 관리: EXPIRE/TTL 규칙이 동작하며 만료된 키가 적절히 제거되는가?

**재현** · `python3 -B -X utf8 main.py`에서 `SET a x` → `TTL a` → `EXPIRE a 1`. 응답 후 1초 이상 기다려 `GET a`와 `TTL a`를 실행한다.

**확인** · 만료 설정 전 TTL은 -1이다. 대기 후 GET은 `(nil)`, TTL은 -2다. 별도의 [시연 13~15번](../presentation/demo.md#필수-명령-10종-시연)으로 덮어쓰기 후 -1도 설명한다.

## B5-1-E05

**공식 질의:** 에러 처리: 잘못된 명령/인자/정수 오류/OOM이 표준 형식으로 출력되는가?

**재현** · `python3 -B -X utf8 main.py`로 [표준 오류 순서](../presentation/demo.md#표준-오류-확인)를 실행한다.

**확인** · 지원하지 않는 명령, 인자 개수, 정수, OOM 오류 4종을 기록한다. 이후 `DBSIZE` 응답을 확인한다. [기존 오류 로그](../progress.md#실제-cli-입출력)

## B5-1-E06

**공식 질의:** 이중 연결 리스트의 노드 구조(prev, next, data)와 핵심 메서드들이 O(1)로 동작하도록 어떻게 구성했는지 설명할 수 있는가?

**재현** · `python3 -B -m unittest discover -s tests -p test_linked_list.py -v`

**확인** · 빈·단일·다중 노드 시험 결과를 확인한다. 참조를 알고 있는 노드의 삽입·삭제·이동에서 바뀌는 링크를 그린다. [소스](../../src/structures/linked_list.py)

## B5-1-E07

**공식 질의:** 해시맵에서 직접 설계한 해시 함수가 어떤 입력을 받아 어떤 과정을 거쳐 인덱스를 만드는지 설명할 수 있는가?

**재현** · `python3 -B -c 'from hash_map import HashMap; m = HashMap(); print(m._hash("a"), m._index("a"), m._index("e"))'`

**확인** · 기본 버킷이 4개일 때 a의 해시 97과 인덱스 1을 계산하고 e도 인덱스 1인 이유를 설명한다. [소스](../../src/structures/hash_map.py)

## B5-1-E08

**공식 질의:** 충돌 해결을 체이닝 방식으로 어떻게 구현했는지(버킷 내부 구조 선택 포함) 설명할 수 있는가?

**재현** · `python3 -B -m unittest discover -s tests -p test_hash_map.py -v`의 `test_collision`과 `test_chain_head`를 확인한다.

**확인** · 같은 버킷의 a와 e가 서로 다른 값을 반환하고 하나를 삭제한 뒤 다른 키가 유지된다. [체이닝 근거](evidence.md#b5-1-e08)

## B5-1-E09

**공식 질의:** 로드 팩터 0.75 초과 시 “버킷 2배 확장”을 어떤 절차로 수행하는지 설명할 수 있는가?

**재현** · `python3 -B -m unittest discover -s tests -p test_hash_map.py -v`에서 E08의 결과를 재사용한다. `test_threshold`와 `test_rehash`를 확인한다.

**확인** · 4개 버킷에 3개가 들어가도 용량이 4다. 4번째 엔트리에서 용량이 8이 되며 기존 값의 조회가 성공한다. [기존 시험](../../tests/unit/test_hash_map.py)

## B5-1-E10

**공식 질의:** LRU 구현에서 “해시맵 + 이중 연결 리스트”가 각각 어떤 역할을 하고, 왜 둘 다 필요한지 설명할 수 있는가?

**재현** · `python3 -B -X utf8 main.py`로 [시연 1~10번](../presentation/demo.md#필수-명령-10종-시연)을 실행한다.

**확인** · 해시맵이 엔트리와 리스트 노드 참조를 찾고, 사용 순서가 제거 대상을 정하는 과정을 설명한다.

## B5-1-E11

**공식 질의:** O(1) LRU 달성 원리를 “조회(해시) + 갱신(리스트 이동)” 관점에서 설명할 수 있는가?

**재현** · E06·E08의 결과를 재사용하거나 각각 `python3 -B -m unittest discover -s tests -p test_linked_list.py -v`와 `python3 -B -m unittest discover -s tests -p test_hash_map.py -v`를 실행한다. [해시 조회](../../src/structures/hash_map.py)와 [노드 이동](../../src/structures/linked_list.py) 소스를 비교한다.

**확인** · 평균 해시 조회 비용과 참조를 알고 있는 리스트 이동 비용을 구분한다. 긴 충돌 체인과 명령 시작 시 만료 정리는 별도로 설명한다.

## B5-1-E12

**공식 질의:** TTL 관리에 힙을 사용한 이유(가장 빠른 만료를 빠르게 찾는 성질)를 설명할 수 있는가?

**재현** · `python3 -B -m unittest discover -s tests -p test_min_heap.py -v` 및 `python3 -B -m unittest discover -s tests -p test_ttl_engine.py -k test_reschedule -v`.

**확인** · 힙 루트의 기한이 가장 이른 이유와 기한을 연장한 키의 예전 힙 항목을 무시하는 이유를 설명한다.

## B5-1-E13

**공식 질의:** 메모리 초과 시 eviction 흐름을 단계별로 설명할 수 있는가? (used_memory 산정/갱신, LRU 제거, evicted_keys 증가 포함)

**재현** · `python3 -B -X utf8 main.py`에서 [기존 30바이트 예시](../progress.md#실제-cli-입출력)의 처음 여섯 명령을 한 줄씩 실행한다.

**확인** · 33바이트에서 먼저 입력한 키의 11바이트가 빠져 22바이트가 된다. 한도 30, 제거 횟수 1을 확인한다.

## B5-1-E14

**공식 질의:** GET 명령어 전체 흐름을 순서대로 설명할 수 있는가? (TTL 확인→삭제 여부→값 반환→LRU 갱신 조건)

**재현** · E04에서 실제 만료된 키를 조회한다. `python3 -B -m unittest discover -s tests -p test_ttl_engine.py -k test_accounting -v` 및 [GET 분기](../../src/core/engine.py)를 참고한다.

**확인** · 만료 확인 → 삭제 → 없는 키 결과와 살아 있는 키의 LRU 갱신을 구분한다.

## B5-1-E15

**공식 질의:** “만약 LRU 대신 LFU정책을 구현한다면 자료구조를 어떻게 변경해야 하는가?”에 합리적으로 답변할 수 있는가?

**재현** · `python3 -B -X utf8 main.py`로 [시연 1~10번](../presentation/demo.md#필수-명령-10종-시연)의 현재 LRU를 확인한다. 접근 횟수가 다른 두 키의 LFU 제거 후보를 종이에 표시한다.

**확인** · 키별 빈도, 빈도 버킷, 최소 빈도 추적, 동률에서의 LRU를 설명한다. LFU는 설계 질문이다.

## B5-1-E16

**공식 질의:** “데이터가 10만 건으로 늘어나면 현재 구조에서 병목이 될 수 있는 부분은 어디이며, 어떻게 개선할 수 있는가?”에 답변할 수 있는가?

**재현** · Linux에서 `python3 -B -m benchmarks.repeat_measurements --repeats 3 --sizes 100000`을 실행한다. [최신 반복 측정](../evidence/evaluation-readiness.md)과 비교하고 이전 수치는 과거 기록으로 구분한다.

**확인** · 입력 10만 건의 체인 분포와 일괄 만료 시간을 기록한다. 정리 뒤 키 수·힙 크기·사용량·자동 제거 횟수는 0이다. [샤딩·병렬화·I/O 개선 설계](../design/scaling-100k.md)는 별도 확장 실험이며 위 명령으로 실현되지 않는다. 이미 기록된 반복 실측을 재사용할 수 있다. 10만 건에서는 해시 충돌·재해싱·TTL 집중·메모리·단일 프로세스·입출력(I/O)이 병목 후보이다. 점진적 재해싱과 만료 분산, 데이터 분할(샤딩), 독립 프로세스 병렬화, 일괄 처리·버퍼링·대기열 제한을 검토한다. 키별 순서·전역 한도·통신 비용을 고려하며 엔진 시간과 실제 I/O 왕복 시간을 분리 측정한다. 확장 방안은 미구현 제안이다.

## B5-1-E17

**공식 질의:** “used_memory에 자료구조 오버헤드까지 포함하는 모델로 바꾸면 무엇이 달라지고, 공정한 비교/채점을 위해 어떤 보정이 필요할지” 설명할 수 있는가?

**재현** · Linux에서 `python3 -B -m benchmarks.repeat_measurements --repeats 3 --sizes 0 100000`을 실행한다. 이미 같은 조건으로 측정한 E16 수치는 재사용할 수 있다.

**확인** · 10만 건의 논리 바이트 688,890과 두 프로세스의 최대 RSS를 별도로 기록한다. 환경, 입력 형식, 측정 시점과 기준선은 [실측 기록](../progress.md#10만-건-충돌-분포와-만료-처리)과 대조한다.

**비교 예시:** 자료구조 오버헤드(노드·포인터·버킷·힙 등)를 used_memory에 포함하면 같은 데이터라도 사용량이 커지고, 같은 maxmemory에서 LRU 자동 제거가 더 일찍 일어나거나 단일 항목의 메모리 부족(OOM)이 발생할 수 있다. INFO used_memory 및 evicted_keys 기대값, 남은 키 수(DBSIZE)·GET 결과까지 달라져 현재 공식 채점 테스트가 실패할 수 있다. 예를 들어 키 a, 값 x는 공식 2바이트이고 가정한 오버헤드 8바이트를 포함하면 10바이트여서 maxmemory=6일 때 기존 SET 성공이 OOM으로 바뀐다(8은 설명용 가정이지 실측값이 아니다). 따라서 현재 공식 UTF-8 키·값 합계 규칙과 테스트 기대값은 그대로 유지하고 실제 RSS·오버헤드는 별도 지표로 측정한다. 새 모델을 공식 채점에 적용한다면 포함 항목·단위·측정 입력·Python 버전·플랫폼·시점·빈 프로세스 기준선·중복 참조 처리 기준을 동일하게 정의하고, 한도·INFO 기대값·경계/초과/OOM/제거 테스트 및 채점 기준을 함께 재설정하여 회귀 검증해야 공정하다. [제12장](../chapters/12-deliverables-and-technical-explanation.md).
