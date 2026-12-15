# Mini Redis 시각 참조 자료

실제 구현에 대응하는 Mermaid 원본이며 GitHub 문서에서 렌더링할 수 있다.

```mermaid
flowchart LR
  A[main.py] --> B[src/cli.py]
  B --> C[Engine.execute]
  C --> D[TTLEngine]
  D --> E[MemoryEngine]
  E --> F[Engine]
  F --> H[HashMap]
  F --> L[DoublyLinkedList]
  F --> M[MinHeap]
  H --> N[CacheEntry]
  N --> L
```

[상세 아키텍처](../../docs/design/architecture.md) · [클래스 관계](../../docs/design/class-design.md) · [발표용 원고](../../docs/presentation/slides.md).
