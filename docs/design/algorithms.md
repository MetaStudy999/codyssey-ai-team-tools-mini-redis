# 핵심 알고리즘

1. 해시: UTF-8 바이트마다 31배 누적 후 32비트로 제한하고 버킷 수의 나머지를 구한다. 충돌 시 연결 체인에서 key를 비교한다. 부하율 0.75 초과 시 버킷을 두 배로 늘려 재배치한다. 함수: [HashMap._hash/_resize](../../src/structures/hash_map.py).
2. 최근 사용 제거(LRU): SET/GET 성공 후 해당 키의 리스트 노드를 머리로 이동한다. 메모리 초과 시 꼬리부터 제거하며 evicted_keys를 증가시킨다. 함수: [move_to_front](../../src/structures/linked_list.py), [_set/_evict](../../src/core/memory_engine.py).
3. 유효기간(TTL): 정수 나노초 만료 시각을 힙에 넣고 루트가 현재 시각 이하인 동안 꺼낸다. 해시 엔트리의 만료 시각과 일치할 때만 삭제한다. TTL 남은 초는 올림 계산한다. 함수: [_purge](../../src/core/engine.py), [TTLEngine](../../src/core/ttl_engine.py), [MinHeap](../../src/structures/min_heap.py).
4. 메모리: key/value를 UTF-8로 바꾸어 바이트 합을 구하고 기존 값을 덮어쓸 때 이전 크기를 차감한다. 단일 엔트리가 한도를 넘으면 저장하지 않는다. 함수: [MemoryEngine.entry_bytes/_set/_delete](../../src/core/memory_engine.py).
