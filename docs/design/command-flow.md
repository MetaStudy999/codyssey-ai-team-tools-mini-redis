# 명령마다 코드까지 연결하는 흐름

공통: repl → Engine.execute (파싱 1회) → TTLEngine → MemoryEngine → Engine 순으로 필요한 계층에 도달 → 결과 반환.

| 명령 | 처리 순서 | 주요 코드 |
|---|---|---|
| SET | 인자 → 만료 정리 → 바이트·단일 한도 → 저장/덮어쓰기 → LRU 갱신 → 필요 시 제거 → OK | [MemoryEngine._set](../../src/core/memory_engine.py) |
| GET | 인자 → 만료 정리 → 해시 검색 → 없으면 nil, 있으면 LRU 갱신 후 값 | [Engine._execute_args](../../src/core/engine.py) |
| DEL | 인자 → 만료 정리 → 조회 → 공통 삭제 → 바이트 감소 → 1/0 | [MemoryEngine._delete](../../src/core/memory_engine.py) |
| EXISTS | 인자 → 만료 정리 → 조회 → 1/0 | [Engine](../../src/core/engine.py) |
| DBSIZE | 인자 → 만료 정리 → 해시 개수 | [Engine](../../src/core/engine.py) |
| KEYS | 인자 → 만료 정리 → 키 순회 → 출력 | [Engine](../../src/core/engine.py) |
| CONFIG SET maxmemory | 인자·정수 → 만료 정리 → 한도 설정 → LRU 제거 | [MemoryEngine](../../src/core/memory_engine.py) |
| INFO memory | 인자 → 만료 정리 → 세 항목 출력 | [MemoryEngine](../../src/core/memory_engine.py) |
| EXPIRE | 인자·정수 → 만료 정리 → 키 조회 → 없으면 0 / 즉시 삭제 또는 힙 등록 → 1 | [TTLEngine](../../src/core/ttl_engine.py) |
| TTL | 인자 → 만료 정리 → 조회 → -2/ -1/ 남은 초 | [TTLEngine](../../src/core/ttl_engine.py) |

```mermaid
flowchart TD
  A[GET key] --> B[인자 검사]
  B --> C[만료 키 정리]
  C --> D{키가 존재하는가?}
  D -- 아니오 --> E[nil 반환]
  D -- 예 --> F[LRU 노드를 머리로 이동]
  F --> G[값 문자열 반환]
```

검증: [정합성 시험](../../tests/integration/test_invariants.py) · [기능 통합 시험](../../tests/integration/test_integration.py) · [실제 CLI](../../tests/runtime/test_runtime.py).
