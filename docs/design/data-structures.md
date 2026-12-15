# 자료구조 설계

| 자료구조 | 역할 | 구현 | 학습 및 검증 |
|---|---|---|---|
| 해시맵 | 키를 값으로 빠르게 연결 | [HashMap](../../src/structures/hash_map.py) | [4장](../chapters/04-hash-map.md) · [단위 시험](../../tests/unit/test_hash_map.py) |
| 이중 연결 리스트 | 최근 사용 순서 추적 | [DoublyLinkedList](../../src/structures/linked_list.py) | [3장](../chapters/03-doubly-linked-list.md) · [단위 시험](../../tests/unit/test_linked_list.py) |
| 최소 힙 | 가장 이른 만료 시각 조회 | [MinHeap](../../src/structures/min_heap.py) | [5장](../chapters/05-min-heap.md) · [단위 시험](../../tests/unit/test_min_heap.py) |

해시맵에서 찾은 CacheEntry가 리스트 노드 참조를 가진다. 노드를 처음부터 검색하지 않고 연결을 재배치하므로 리스트 이동은 O(1)이다. 힙 루트는 최소 만료 시각이지만 힙 전체는 정렬 배열이 아니다. 힙과 해시맵의 현재 만료 시각을 비교하여 무효 기록을 건너뛴다.
