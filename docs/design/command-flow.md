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

주의: GET은 값을 반환하면서 LRU 순서를 바꾸고, EXISTS/DBSIZE/KEYS/INFO/TTL도 만료 정리로 상태를 바꿀 수 있다. 유효한 명령의 실행 경로에서 정리한다. 잘못된 명령이나 인자는 정리 전 오류를 반환할 수 있다.

검증: [정합성 시험](../../tests/integration/test_invariants.py) · [기능 통합 시험](../../tests/integration/test_integration.py) · [실제 CLI](../../tests/runtime/test_runtime.py).

## 명령 그룹별 눈으로 따라가는 흐름

### 1. SET (저장), GET (조회), DEL (삭제)

```mermaid
flowchart TD
    A[공통 입력 분석] --> B[만료 정리]
    B --> C{명령 선택}
    C -->|SET| S[문자열 UTF-8 크기 확인]
    S --> O{단일 항목 한도 초과?}
    O -->|예| E[OOM 오류]
    O -->|아니오| W[새 값 저장 또는 덮어쓰기]
    W --> L[TTL 초기화 및 LRU 머리 갱신]
    L --> M[사용량 반영 후 필요시 꼬리 제거]
    M --> OK[OK]
    C -->|GET| G{해시에서 키 발견?}
    G -->|아니오| N[nil 반환]
    G -->|예| GM[LRU 머리 이동 후 값 반환]
    C -->|DEL| D[공통 삭제 함수]
    D --> R[존재 여부에 따라 1 또는 0]
```

### 2. EXISTS, DBSIZE, KEYS (정보 확인)

```mermaid
flowchart LR
    P[만료 정리] --> X[EXISTS: 존재 확인]
    P --> Z[DBSIZE: 키 개수]
    P --> K[KEYS: 버킷과 체인 순회]
    X --> A[정수 1 또는 0]
    Z --> B[정수 키 개수]
    K --> C[키 목록 또는 빈 배열]
```

### 3. CONFIG SET maxmemory, INFO memory (메모리 관리)

```mermaid
flowchart TD
    A[입력 인자 확인] --> B{명령}
    B -->|CONFIG| C[정수 유효성 검사 후 만료 정리]
    C --> D[메모리 한도 설정]
    D --> E{한도 초과?}
    E -->|예| F[LRU 꼬리 삭제 및 제거 수 증가]
    F --> E
    E -->|아니오| G[OK]
    B -->|INFO| H[만료 정리]
    H --> I[사용량, 한도, 자동 제거 누적 수 출력]
```

### 4. EXPIRE, TTL (유효기간)

```mermaid
flowchart TD
    A[인자 확인 및 만료 정리] --> B{명령}
    B -->|EXPIRE| C{키 존재?}
    C -->|아니오| D[정수 0]
    C -->|예| E{초가 0 이하?}
    E -->|예| F[공통 삭제]
    E -->|아니오| G[만료 시각 계산 및 최소 힙 등록]
    F --> H[정수 1]
    G --> H
    B -->|TTL| I{존재?}
    I -->|아니오| J[정수 -2]
    I -->|예| K{기한 있음?}
    K -->|아니오| L[정수 -1]
    K -->|예| M[남은 초 올림 계산]
```

[실제 CLI 캡처](../evidence/evaluation-readiness.md) · [코드 읽기 가이드](code-reading-guide.md).

## 자동 제거 흐름

```mermaid
flowchart TD
    S[만료 정리 및 단일 항목 한도 검사] --> W[성공 저장 또는 덮어쓰기]
    W --> U[기존 바이트 차감 및 새 바이트 반영]
    U --> C{양수 한도 초과?}
    C -- 예 --> T[LRU 꼬리 키 선택]
    T --> D[공통 삭제 해시 LRU TTL 무효화]
    D --> B[삭제 키 바이트 차감]
    B --> E[evicted_keys 1 증가]
    E --> C
    C -- 아니오 --> R[정상 응답]
```

단일 항목 자체가 한도를 초과하면 저장 전에 OOM을 반환한다. TTL 만료·직접 DEL은 자동 제거 횟수를 증가시키지 않는다. [한 SET의 복수 제거와 반복 초과 시험](../../tests/integration/test_nato_review.py).
