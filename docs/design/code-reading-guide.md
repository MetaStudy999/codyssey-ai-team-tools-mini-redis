# 입문자를 위한 코드 읽기 지도

공식 12장 목차를 보존하고, 완성된 제품 코드를 읽을 때 아래 순서를 추천한다.

| 순서 | 확인할 코드 | 입력 → 산출물/상태 |
|---|---|---|
| 1 | [main.py](../../main.py) → [repl](../../src/cli.py) | 명령 한 줄 → 엔진 호출 → 출력 |
| 2 | [Engine.execute](../../src/core/engine.py) | 명령 문자열 → 파싱한 인자 → 결과 문자열 |
| 3 | [HashMap](../../src/structures/hash_map.py) | 문자열 키 → 버킷 위치 → 엔트리(또는 None) |
| 4 | [DoublyLinkedList](../../src/structures/linked_list.py) | 노드 참조 → 고정 개수 연결 변경 |
| 5 | [MinHeap](../../src/structures/min_heap.py) | 만료 시각·키 쌍 → 최솟값 조회/제거 |
| 6 | [MemoryEngine](../../src/core/memory_engine.py) | 키·값·한도 → 논리 바이트와 LRU 갱신 |
| 7 | [TTLEngine](../../src/core/ttl_engine.py) | 키·만료 초 → 유효기간 설정 또는 남은 초 |

### 함수가 받는 것과 돌려주는 것

- `HashMap.put(key, value)`: key는 문자열, value는 저장 객체이며 반환값 없이 맵을 갱신한다.
- `HashMap.get(key)`: 값 객체 또는 None. 실제 엔진에서는 CacheEntry 참조이므로 LRU 노드를 바로 찾는다.
- `DoublyLinkedList.move_to_front(node)`: 해당 리스트에 소속된 ListNode를 머리로 옮기고 같은 노드를 반환한다.
- `MinHeap.peek()`: 가장 작은 (만료 나노초, 키) 쌍 또는 None을 반환한다. 배열 자체가 정렬되어 있지는 않다.
- `MemoryEngine.entry_bytes(key, value)`: 두 문자열의 UTF-8 바이트 길이 합(정수)이다.
- `Engine._purge()`: 정수 나노초 기준 시각을 반환하며, 기한이 지난 유효 엔트리만 공통 삭제 경로로 제거한다.
- `Engine.execute(line)`: 모든 명령을 한 번 파싱한 후 각 엔진의 `_execute_args`로 전달한다.
- `MemoryEngine._delete(key)`: 실제 삭제 여부 1/0을 반환하면서 기존 바이트 수를 차감한다.

### 스스로 이해하는 연습
1. SET a x, SET b y 뒤에 GET a를 실행하면 누가 LRU 꼬리에 있는지 그려 본다.
2. EXPIRE a 1 후 1초 이상 지난 시점에 GET a를 실행하면 왜 (nil)이며 자동 제거 횟수가 그대로인지 설명한다.
3. [명령별 흐름](command-flow.md)과 [실제 시험](../../tests/integration/test_invariants.py)을 비교하여 어떤 상태가 변경되고 무엇이 그대로인지 확인한다.

**학습 포인트:** 변수 이름과 주석은 역할을 알려 준다. 반환값과 상태 변경을 함께 추적해야 전체 동작을 이해할 수 있다. 이전 루트 모듈은 가져오기 호환 파일이며 실제 제품 동작은 src/에 있다.

### 디버깅할 때 확인하는 변수
| 변수·객체 | 확인할 질문 |
|---|---|
| `args`, `cmd` | 입력이 어떻게 나뉘고 어느 계층에서 처리되는가? |
| `data`, `entry`, `entry.node` | 키 찾기와 연결 리스트 위치 참조는 어떻게 이어지는가? |
| `lru.head`, `lru.tail` | 가장 최근에 사용한 키와 제거할 후보는 무엇인가? |
| `entry.expires`, `heap.peek()` | 현재 키의 기한과 가장 이른 예약 기록이 일치하는가? |
| `used_memory`, `maxmemory`, `evicted_keys` | 바이트가 얼마나 변했고 제거 이유는 무엇인가? |

[그림으로 보는 상태 변화](data-structures.md#세-자료구조의-동작을-눈으로-따라가기) · [최종 평가 준비 안내](../evaluation/final-review.md).
