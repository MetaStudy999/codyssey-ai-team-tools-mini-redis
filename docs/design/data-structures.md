# 자료구조 설계

| 자료구조 | 역할 | 구현 | 학습 및 검증 |
|---|---|---|---|
| 해시맵 | 키를 값으로 빠르게 연결 | [HashMap](../../src/structures/hash_map.py) | [4장](../chapters/04-hash-map.md) · [단위 시험](../../tests/unit/test_hash_map.py) |
| 이중 연결 리스트 | 최근 사용 순서 추적 | [DoublyLinkedList](../../src/structures/linked_list.py) | [3장](../chapters/03-doubly-linked-list.md) · [단위 시험](../../tests/unit/test_linked_list.py) |
| 최소 힙 | 가장 이른 만료 시각 조회 | [MinHeap](../../src/structures/min_heap.py) | [5장](../chapters/05-min-heap.md) · [단위 시험](../../tests/unit/test_min_heap.py) |

해시맵에서 찾은 CacheEntry가 리스트 노드 참조를 가진다. 노드를 처음부터 검색하지 않고 연결을 재배치하므로 리스트 이동은 O(1)이다. 힙 루트는 최소 만료 시각이지만 힙 전체는 정렬 배열이 아니다. 힙과 해시맵의 현재 만료 시각을 비교하여 무효 기록을 건너뛴다.

## 세 자료구조의 동작을 눈으로 따라가기

아래는 코드 규칙을 설명하는 예시이며 새 실측 화면이 아니다.

### 해시맵: 충돌과 확장
초기 버킷 4개에서 한 글자 키 a와 e의 해시 값은 각각 UTF-8 바이트 97, 101이다. 둘 다 4로 나눈 나머지가 1이므로 같은 버킷을 사용하지만, 원래 키를 비교해 구분한다.

```text
버킷 0: 비어 있음
버킷 1: [e → 값] → [a → 값] → None
버킷 2: 비어 있음
버킷 3: 비어 있음
```

세 키는 부하율 3/4=0.75이므로 그대로, 네 번째 서로 다른 키가 추가되면 4/4=1로 기준을 초과하여 버킷 수 8로 확장하며 각 키의 인덱스를 다시 계산한다. [충돌·확장 시험](../../tests/unit/test_hash_map.py).

### 이중 연결 리스트: 조회와 자동 제거
한도를 4바이트로 하고 SET a x, SET b y를 실행한다. 키마다 2바이트다.

```text
SET 두 번: head → b ⇄ a ← tail
GET a:     head → a ⇄ b ← tail
SET c z:  head → c ⇄ a ⇄ b ← tail
제거 후:   head → c ⇄ a ← tail    (b 삭제, 사용량 4)
```

노드 주소를 해시맵 엔트리가 가지고 있어 리스트를 처음부터 찾지 않는다. [순서 시험](../../tests/unit/test_memory_engine.py).

### 최소 힙: 만료 시간과 무효 기록
정수 초로 단순화한 예시다(제품은 나노초 저장). 가상 시각 0에서 a에 2초, b에 5초, 다시 a에 8초를 예약한다.

```text
힙 루트 (2,a)
        /    \
     (5,b)  (8,a)
현재 기한: a=8, b=5
```

2초: (2,a)는 현재 기한과 불일치하므로 기록만 제거. 5초: b 삭제. 8초: a 삭제. 삭제 때 논리 메모리와 LRU가 함께 갱신되고 자동 제거 횟수는 늘지 않는다. [재설정 시험](../../tests/integration/test_invariants.py).
