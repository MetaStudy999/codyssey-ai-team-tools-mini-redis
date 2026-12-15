# 메모리 내부 객체와 필드

관계형 DB 테이블 또는 ERD가 아니라 파이썬 객체의 연결 관계다. 값의 영속 저장은 구현하지 않는다.

| 객체 | 필드 | 자료형/의미 | 생명주기 |
|---|---|---|---|
| HashEntry | key, value, next | 문자열 키, CacheEntry 참조, 다음 충돌 노드 또는 None | 해시 저장·갱신·삭제 |
| CacheEntry | value | 저장 문자열 | SET으로 생성·갱신 |
| CacheEntry | node | ListNode 참조 | 신규 SET 생성, LRU 이동 시 참조 유지, 삭제 시 제거 |
| CacheEntry | expires | 정수 나노초 또는 None | EXPIRE 설정, SET/DEL 무효화 |
| ListNode | data, prev, next, _owner | 키, 이전/다음 노드, 소유 리스트 | SET에서 생성, 성공한 GET/SET 이동, 삭제 시 분리 |
| 최소 힙 원소 | (expire_at, key) | 정수 나노초, 문자열 키 | EXPIRE 삽입, 만료 정리 시 꺼냄 |
| MemoryEngine | used_memory, maxmemory, evicted_keys | 정수 논리 바이트/한도/누적 제거 수 | 설정 또는 명령 수행 시 갱신 |

힙에는 CacheEntry 직접 참조가 아닌 (시각, 키)가 저장된다. 삭제·덮어쓰기·재설정 시 오래된 항목은 즉시 무효화되고 힙에서는 기한 도달 후 제거할 수 있다. 메모리 한도 공식은 구조 오버헤드를 제외한다. [정합성](invariants.md).
