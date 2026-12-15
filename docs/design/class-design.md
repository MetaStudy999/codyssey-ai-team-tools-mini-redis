# 클래스 설계

```mermaid
classDiagram
    Engine <|-- MemoryEngine
    MemoryEngine <|-- TTLEngine
    Engine *-- HashMap
    Engine *-- DoublyLinkedList
    Engine *-- MinHeap
    HashMap o-- HashEntry
    HashEntry --> CacheEntry : value
    CacheEntry --> ListNode : node
    DoublyLinkedList o-- ListNode
```

Engine.execute는 공통 파싱, 각 계층의 _execute_args는 정책별 분기 책임을 가진다. MemoryEngine._delete의 재정의로 만료·명령·자동 제거 모두 동일한 사용량 갱신을 거친다.

기존 Entry 이름은 의미가 다른 클래스 두 곳에 있었다. 실제 이름을 CacheEntry와 HashEntry로 구분하고 Node를 ListNode로 명확화했다. 기존 Entry/Node 가져오기는 별칭으로 유지한다. [모듈 책임](module-design.md) · [데이터 필드](data-model.md).
