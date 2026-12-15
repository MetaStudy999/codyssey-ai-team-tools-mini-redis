# 시스템 아키텍처

[통합 설계](README.md) · [시각 관계도](../../assets/diagrams/architecture.md)

```mermaid
flowchart TD
  U[사용자] --> M[main.py 실행 진입점]
  M --> CLI[src/cli.py : repl]
  CLI --> P[Engine.execute : 입력 분석 1회]
  P --> T[TTLEngine._execute_args]
  T --> ME[MemoryEngine._execute_args]
  ME --> E[Engine._execute_args]
  E --> H[HashMap : 키 조회]
  E --> L[DoublyLinkedList : LRU 순서]
  E --> Q[MinHeap : 만료 시간]
  T --> Q
  ME --> L
  CLI --> O[표준 문자열 결과 출력]
```

명령이 TTL 계층에서 처리되면 하위 명령 분기로 내려가지 않는다. MemoryEngine은 SET/CONFIG/INFO를 가로채고 기본 문자열 명령은 Engine이 처리한다. 삭제와 만료 정리는 공통 경로로 연결되어 메모리 갱신을 보존한다. 세 자료구조 객체는 Engine 생성자가 초기화한다.

원본 코드: [CLI](../../src/cli.py) · [기본 엔진](../../src/core/engine.py) · [메모리](../../src/core/memory_engine.py) · [TTL](../../src/core/ttl_engine.py).

### 저장소 경계
src는 제품, tests는 시험, benchmarks는 성능 측정, docs는 학습·설계·평가·발표, archive/legacy는 이전 자료 원본이다. 루트 모듈은 기존 실습 호환용이다. 라이브러리를 설치하거나 설정을 수정할 필요 없이 루트에서 `python3 -B main.py`로 실행한다.
