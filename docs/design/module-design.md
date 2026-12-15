# 모듈과 주요 함수 책임

| 파일 | 함수·클래스 | 입력 → 역할 → 출력 |
|---|---|---|
| [main.py](../../main.py) | repl | CLI 실행 진입점 |
| [cli.py](../../src/cli.py) | repl | reader/writer/engine → 입력 반복 → 출력, 종료 |
| [engine.py](../../src/core/engine.py) | execute, _execute_args | 명령 문자열 → 한 번 파싱 후 기본 명령 분기 → Redis 스타일 문자열 |
| [engine.py](../../src/core/engine.py) | _purge, _delete | 시각/키 → 만료 정리 및 공통 삭제 → 시각/삭제 수 |
| [memory_engine.py](../../src/core/memory_engine.py) | entry_bytes, _set, _evict, _delete | 키/값/한도 → UTF-8 계산, 저장, LRU 제거 → 결과 또는 상태 변경 |
| [ttl_engine.py](../../src/core/ttl_engine.py) | _execute_args | EXPIRE/TTL 인자 → 만료 검증·설정·조회 → 정수 형태 문자열 |
| [hash_map.py](../../src/structures/hash_map.py) | put/get/remove/contains/keys/size | 키/값 → 해시·체인 연산 → 값/존재/목록/수 |
| [linked_list.py](../../src/structures/linked_list.py) | insert_front/back, remove_front/back, remove_node, move_to_front | 값 또는 노드 참조 → 연결 갱신 → 노드 또는 데이터 |
| [min_heap.py](../../src/structures/min_heap.py) | push/pop/peek/size | 만료 쌍 → 배열 힙 갱신·조회 → 원소 또는 수 |

단일 입력 파서와 각 엔진의 기존 정책 분기를 유지하여 동일한 명령 문자열 반환 형식을 보존했다. 임의의 신규 명령은 추가하지 않는다.
