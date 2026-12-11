# B5-1 제6장. String 저장 엔진과 기본 명령어

> 교안 V1.0 · 공식 원문 4.2.1~4.2.7 기반. 독립 시험 8/8 PASS. 메모리 제한, 공개 TTL 및 전체 CLI는 후속 장 범위다.

[제5장](05-min-heap.md) · [공식 원문](../mission.md) · [실습](../labs/06-string-engine-and-commands.md)

## 학습 목표

- 세 자료구조를 연결하고 String 명령 6개를 구현한다.
- 성공 SET/GET만 LRU를 갱신하는 이유를 설명한다.
- 삭제·만료·덮어쓰기의 상태 일관성을 검증한다.
- Redis 스타일 출력과 실제 시험 증거를 연결한다.

## 6.1 키-값 엔트리와 세 자료구조 연결

해시맵(Hash Map)은 키로 엔트리를 찾는다. 이중 연결 리스트(Doubly Linked List, DLL)는 최근 사용 순서(LRU, Least Recently Used)를 저장한다. 최소 힙(Min Heap)은 가장 이른 만료 시각을 찾는다. 엔트리는 문자열 value, 리스트 node 참조, expires 만료 시각을 가진다. 실제 제품 코드에서 dict/set/collections를 키-값 저장소로 대체하지 않는다.

```mermaid
flowchart LR
 A[문자열 명령] --> B[Engine]
 B --> C[HashMap: key to Entry]
 C --> D[Entry: value node expires]
 D --> E[DLL: 최근 사용 순서]
 B --> F[MinHeap: 시각과 키]
```

만료 시간은 단조 시계(monotonic clock)의 내부 시각으로 비교한다. 시험은 가상 시계를 주입하므로 실제 대기 없이 경계값을 확인할 수 있다. 공개 EXPIRE/TTL 명령은 제8장에 구현한다. schedule_for_test는 시험 전용 내부 함수이다.

## 6.2 SET/GET·성공 시 LRU 추적 연결

SET 신규 키는 리스트 앞에 삽입한 노드 참조와 함께 해시맵에 저장한다. 기존 키는 값 변경, 만료 초기화, 노드의 맨 앞 이동을 수행한다. GET은 명령 처리 전에 만료 정리를 수행하고 존재하는 값만 반환하면서 LRU를 갱신한다. 미존재/만료 GET은 (nil)이며 LRU 갱신을 하지 않는다.

| 순서 | 명령 | MRU(최근 사용) → LRU |
|---|---|---|
| 1 | SET a x | a |
| 2 | SET b y | b, a |
| 3 | GET a | a, b |
| 4 | GET missing | a, b |

메모리 한도와 used_memory·evicted_keys는 제7장에 추가한다. 현재 SET은 용량 초과에 따른 자동 제거 기능을 구현하지 않는다.

## 6.3 DEL/EXISTS·관련 상태 제거

DEL은 엔트리의 만료 상태를 무효화하고 리스트 노드 및 해시맵 엔트리를 제거한다. 없는 키는 0, 성공은 1이다. EXISTS는 존재 여부만 확인하며 LRU를 갱신하지 않는다.

힙의 오래된 항목은 지연 삭제(Lazy Deletion) 방식으로 다룬다. pop 시 현재 엔트리의 expires와 비교하며 이미 삭제되었거나 갱신된 항목은 무시한다. DEL은 논리적으로 TTL 상태를 제거하되 물리적 힙 항목은 기한 도달 시 정리된다. 동일 키의 재삽입이나 만료 변경이 이전 항목으로 잘못 삭제되지 않는지 시험한다. 이 방식의 장기 메모리 비용과 힙 정리 전략은 제8장에서 검토한다.

## 6.4 DBSIZE/KEYS와 Redis 스타일 출력

| 명령 | 출력 예 |
|---|---|
| SET a "hello world" | OK |
| GET a | "hello world" |
| GET missing | (nil) |
| DEL a / EXISTS a | (integer) 1 또는 0 |
| DBSIZE | (integer) N |
| KEYS | 키를 한 줄씩 표시, 비어 있으면 (empty array) |

KEYS의 정렬 순서는 요구되지 않으며 패턴 매칭도 범위 밖이다. shlex.split은 따옴표를 처리하고 json.dumps는 문자열 표시에서 따옴표·특수문자를 안전하게 표현한다. 공개 명령의 문법, 전체 반복 입력(REPL), 메모리 및 TTL 통합은 후속 장에서 완성한다.

## 평가 연결

[B5-1-E01](../evaluation/EVALUATION_GUIDE.md#b5-1-e01) · [B5-1-E13](../evaluation/EVALUATION_GUIDE.md#b5-1-e13) · [B5-1-E14](../evaluation/EVALUATION_GUIDE.md#b5-1-e14)

E01 기본 명령, E14 만료 우선·LRU 갱신, E13은 후속 메모리 제한 연계다. [추적표](../evaluation/traceability.md)는 유지한다.

## 이해 확인

1. 해시맵에 노드 참조를 저장하는 이유는? — 리스트 재탐색을 피하기 위해서다.
2. 없는 키 GET이 LRU를 바꾸는가? — 아니다.
3. 기존 SET 후 이전 TTL은? — 무효화한다.
4. 삭제한 키의 힙 항목은? — 유효 만료 정보와 대조하여 무시할 수 있다.
5. KEYS가 항상 정렬되는가? — 공식 요구가 아니다.

## 다음 장

제7장. 메모리 제한과 LRU 자동 제거.
