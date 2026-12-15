# 미션 5-1. 정보를 엄청 빠르게 찾아주는 작은 저장소 만들기

> 미션 B5-1 — Mini Redis
>
> 기준: 사용자가 제공한 미션 5-1 원문(2026-12-12). 기능 요구사항, 수치, 명령어, 제약 및 예시를 유지하여 Markdown으로 정리한다. 평가항목은 별도 문서로 관리한다.

| 항목 | 내용 |
|---|---|
| 분야 | AI/SW 기초 |
| 구분 | 자료구조와 알고리즘 |
| 학습시간 | 80시간 |
| 필수/선택 | 필수 |
| 미션 제목 | 정보를 엄청 빠르게 찾아주는 작은 저장소 만들기 |
| 개발환경 | Python 3.8 이상 |

## 문제기술 — 기술적 설명

## 1. 미션 소개

Redis를 사용해도 왜 빠른지 설명하기 어려운 이유는 내부 자료구조를 직접 구현해 본 경험이 드물기 때문이다. 해시맵, 이중 연결 리스트, 힙을 밑바닥부터 구현하면서 LRU와 TTL이 어떻게 동작하는지 직접 확인한다.

Redis는 전 세계에서 가장 널리 사용되는 메모리 기반 키-값 저장소(In-Memory Key-Value 데이터 저장소)이다. 캐시, 메시지 브로커, 세션 저장소 등 다양한 용도로 활용되며, 그 핵심에는 효율적인 자료구조가 있다.

이번 미션에서는 Redis의 핵심 기능을 직접 구현하며 명령줄 인터페이스(Command Line Interface, CLI) 기반 Mini Redis를 완성한다. 해시맵, 이중 연결 리스트, 힙 같은 자료구조를 밑바닥부터 구현하면서 평소 사용하던 내장 자료형의 내부 동작 원리를 깊이 이해한다.

또한 실제 Redis가 메모리 제한 환경에서 최근에 가장 오래 사용하지 않은 데이터를 제거하는 방식(Least Recently Used, LRU)으로 데이터를 자동 제거하고, 데이터 유효 기간(Time To Live, TTL)을 통해 만료 시간을 관리하는 방법을 직접 구현한다. 이 경험은 이후 알고리즘 학습, 코딩 테스트, 실제 서비스 성능 최적화로 확장될 수 있다.

## 2. 최종 결과물

다음 기능이 정상 동작하는 **CLI 기반 Mini Redis 프로그램 1개**를 완성한다.

### 2.1 String 타입 기본 명령어 (6개)

| 명령어 | 기능 |
|---|---|
| SET | 키에 값 저장 (성공 시 내부 LRU 추적 업데이트) |
| GET | 키의 값 조회 (성공 시 내부 LRU 추적 업데이트) |
| DEL | 키 삭제 |
| EXISTS | 키 존재 여부 확인 |
| DBSIZE | 전체 키 개수 반환 |
| KEYS | 전체 키 목록 출력 (패턴 매칭 미구현) |

### 2.2 메모리 관리 명령어 (2개)

| 명령어 | 기능 |
|---|---|
| CONFIG SET maxmemory | 최대 메모리 제한 설정 (바이트 단위) |
| INFO memory | 현재 메모리 사용량, 제한, 제거된 키 개수 확인 |

### 2.3 TTL 관리 명령어 (2개)

| 명령어 | 기능 |
|---|---|
| EXPIRE | 키의 만료 시간 설정 (초 단위) |
| TTL | 키의 남은 만료 시간 조회 |

### 2.4 CLI 인터페이스

- 사용자가 명령어를 입력하면 즉시 실행 결과를 확인할 수 있는 반복형 실행 환경(Read-Eval-Print Loop, REPL).
- 명령어 파싱, 실행, 결과 출력이 반복적으로 동작한다.

## 3. 과제 목표

이 과제를 마친 후 학습자는 다음을 스스로 설명할 수 있어야 한다.

1. 해시맵의 해시 함수와 충돌 해결 방식(체이닝)을 구현 코드를 기반으로 설명할 수 있다.
2. 이중 연결 리스트와 해시맵을 조합하여 O(1) LRU 추적이 가능한 이유를 설명할 수 있다.
3. 힙이 TTL 만료 시간 관리에 적합한 이유를 설명할 수 있다.
4. 메모리 제한 환경에서 LRU 정책으로 데이터를 제거하는 전체 흐름(used_memory 갱신 포함)을 설명할 수 있다.

## 4. 기능 요구사항 (필수)

다음 요구사항을 모두 만족해야 한다.

### 4.1 기본 자료구조 직접 구현

내장 Key-Value 컬렉션으로 대체하지 않는다.

#### 4.1.1 이중 연결 리스트 (Doubly Linked List)

- 노드 구조: `prev`, `next`, `data` 필드
- 주요 메서드:
  - `insert_front`
  - `insert_back`
  - `remove_front`
  - `remove_back`
  - `remove_node`
  - `move_to_front`
- 모든 삽입/삭제/이동 연산은 **O(1)** 이어야 한다.

#### 4.1.2 해시맵 (Hash Map, 체이닝 방식)

- 주요 메서드: `put`, `get`, `remove`, `contains`, `keys`, `size`
- 해시 함수는 직접 설계해야 한다.
- 충돌 해결은 체이닝 방식으로 구현해야 한다(권장: 이중 연결 리스트 재사용).
- 로드 팩터(부하율) **0.75 초과 시 버킷을 2배 확장**해야 한다.

#### 4.1.3 힙 (Min Heap, 최소 힙)

- 주요 메서드: `push`, `pop`, `peek`, `size`
- `_heapify_up`, `_heapify_down` 구현 필요
- TTL 만료 관리를 위해 `(expire_at, key)` 형태의 요소를 다룰 수 있어야 한다.

### 4.2 String 타입 명령어 (Redis 스타일 출력)

#### 4.2.1 공통 규칙

- 키 기반 명령어는 실행 전 만료 여부를 먼저 확인할 수 있어야 한다. 만료된 키는 삭제 후 없는 키처럼 처리한다.
- 출력은 Redis 스타일을 따른다: `OK`, `(nil)`, `(integer) N`, `(error) ...`

#### 4.2.2 SET key value

- 성공 시 `OK`.
- 메모리 초과 시 LRU 제거를 수행한다(4.3 참조).
- 기존 키를 덮어쓰면 기존 TTL을 초기화(삭제)한다.
- 성공 시 내부 LRU 추적을 갱신한다(2.1 참조).

#### 4.2.3 GET key

- 키가 없거나 만료된 경우 `(nil)`.
- 존재하는 경우 `"value"` 형태로 반환한다.
- 반환에 성공한 경우에만 LRU를 갱신한다. 만료로 삭제된 경우는 갱신하지 않는다.

#### 4.2.4 DEL key

- 삭제 성공 시 `(integer) 1`.
- 키가 없으면 `(integer) 0`.
- 삭제 시 LRU/TTL 관련 구조에서도 해당 엔트리를 함께 제거해야 한다.

#### 4.2.5 EXISTS key

- 존재하면 `(integer) 1`.
- 없으면 `(integer) 0`.

#### 4.2.6 DBSIZE

- 현재 저장된 키 개수를 `(integer) N`으로 반환한다.

#### 4.2.7 KEYS

- 전체 키 목록을 배열 형태로 출력한다.
- 정렬 및 순서는 요구하지 않는다. 패턴 매칭은 구현하지 않는다.
- 출력 예시:

```text
"user:2"
"user:3"
```

- 키가 없으면 `(empty array)` 같은 형태로 비어 있음을 표현해도 된다.

### 4.3 메모리 관리 및 LRU 자동 제거

#### 4.3.1 CONFIG SET maxmemory bytes

- bytes는 0 이상의 정수이다.
- 0은 무제한으로 간주한다.
- 성공 시 `OK`.
- 정수 파싱 실패 시 에러 표준을 따른다.

#### 4.3.2 INFO memory

다음 3개 항목을 최소 포함하여 출력한다(표현 형태는 동일하면 됨).

```text
used_memory:<number>
maxmemory:<number>
evicted_keys:<number>
```

#### 4.3.3 used_memory 산정 기준 (공식)

```text
used_memory = Σ( len(utf8(key)) + len(utf8(value)) )
```

- 키와 값을 UTF-8로 인코딩했을 때의 바이트 길이 합계를 계산한다.
- 자료구조(노드/포인터/버킷 등) 오버헤드는 계산에서 제외한다.

#### 4.3.4 LRU 제거 규칙

- maxmemory > 0이고 SET 이후 used_memory가 maxmemory를 초과하면, used_memory가 maxmemory 이하가 될 때까지 가장 오래 사용되지 않은 키(LRU)부터 제거한다.
- 제거된 키는 evicted_keys에 누적 카운트한다.
- 단일 엔트리(키+값) 자체가 maxmemory를 초과하면 저장하지 않고 메모리 부족(OOM) 에러를 출력한다.

### 4.4 TTL 관리 (힙 기반)

#### 4.4.1 EXPIRE key seconds

- key가 없으면 `(integer) 0`.
- seconds가 0 이하라면 즉시 만료로 처리해도 된다. 존재하면 삭제 후 `(integer) 1`.
- 정상 설정 시 `(integer) 1`.

#### 4.4.2 TTL key

| 조건 | 출력 |
|---|---|
| key가 없음 | `(integer) -2` |
| key는 존재하지만 만료 시간이 없음 | `(integer) -1` |
| 만료 시간이 있음 | 남은 초를 `(integer) N`으로 반환 |

#### 4.4.3 TTL/LRU 엣지 케이스 최소 규칙 (명시)

- 만료된 키는 GET 시 먼저 삭제 후 `(nil)`을 반환하며 LRU 갱신은 하지 않는다.
- SET이 기존 키를 덮어쓸 때 TTL은 초기화(삭제)한다.
- EXPIRE를 없는 키에 호출하면 `(integer) 0`이다.
- DEL은 데이터/TTL/LRU 모든 구조에서 엔트리를 함께 제거한다.
- 구현 방식은 힙을 통해 가장 빠른 만료를 빠르게 찾을 수 있어야 한다는 목표를 만족하면 된다. 예: 지연 삭제(lazy deletion) 전략 등은 구현 선택 사항이다.

### 4.5 에러 처리 표준 및 CLI 인터페이스

#### 4.5.1 CLI

- `mini-redis>` 프롬프트 출력
- 사용자 입력을 읽고 명령어 파싱 및 실행
- `exit` 또는 `quit`으로 종료 가능

#### 4.5.2 에러 출력 (표준 형식 예시)

| 오류 | 출력 |
|---|---|
| 잘못된 명령 | `(error) ERR unknown command '<cmd>'` |
| 인자 개수 오류 | `(error) ERR wrong number of arguments for '<cmd>' command` |
| 정수 파싱 실패 | `(error) ERR value is not an integer or out of range` |
| 메모리 초과(OOM) | `(error) OOM command not allowed when used_memory > 'maxmemory'` |

#### 4.5.3 값 파싱

- 예시처럼 `"Alice"` 같은 따옴표 입력을 허용한다. 구현 난이도에 따라 단순 규칙으로 처리할 수 있다.
- 최소 요구: 공백이 없는 값 / 큰따옴표로 감싼 값 중 하나의 방식은 지원한다.

## 5. 보너스 과제 (선택)

### 5.1 동적 배열 직접 구현

- 동적 배열을 직접 구현하고 `append`, `get`, `set`, `remove` 및 capacity 2배 확장 로직을 포함한다.
- 해시맵 버킷 테이블 확장/힙 내부 저장소에 배열 확장 개념을 적용할 수 있다.

### 5.2 스택/큐/덱 이해와 활용

- 스택(Stack), 큐(Queue), 덱(Deque)의 개념을 조사하고 `STACK_QUEUE_DEQUE.md`로 문서화한다.
- Pub/Sub(보너스 5)나 커맨드 히스토리 같은 큐 기반 기능의 기반이 된다.

### 5.3 이진 트리와 순회 알고리즘

- 이진 트리 구현 및 전위/중위/후위/레벨 순회를 구현한다.
- 힙이 완전 이진 트리를 배열로 표현한다는 관점을 더 단단히 만든다.

### 5.4 이진 탐색 트리 (Binary Search Tree, BST)

- BST 삽입/탐색/삭제 및 중위 순회 정렬 결과를 구현한다.
- 추후 키 정렬/범위 조회 같은 확장 기능의 기반이 된다.

### 5.5 Pub/Sub 기능 구현

- `PUBLISH`, `SUBSCRIBE` 명령어를 추가하고 채널 기반 발행/구독(Publish/Subscribe) 메시징을 구현한다.
- 구현한 연결 리스트를 메시지 큐(구독자별 버퍼 등)로 재활용할 수 있다.

## 6. 개발 환경

- Python 3.8 이상

## 7. 제약 사항

### 7.1 라이브러리/내장 자료형 제한 (학습 목적)

- `dict`, `set`, `collections` 사용 금지.
- 단, 고정 길이 배열/인덱스 접근 수준의 저장소가 필요하다면 제한적으로 사용할 수 있는 구현 방식을 선택한다.
- 내장 컬렉션으로 해시맵/캐시를 대체하는 방식은 금지한다(예: dict로 put/get 구현 금지).

### 7.2 구조

- 각 자료구조(해시맵/이중 연결 리스트/힙)는 독립된 모듈/파일로 분리한다.
- 핵심 클래스/함수에는 주석 또는 문서 문자열(docstring)을 작성한다.

### 7.3 기능 범위

- 네트워크 통신은 구현하지 않는다(오직 CLI).
- 데이터 영속성(파일 저장)은 구현하지 않는다.
- Redis의 복잡 자료형(List/Set/Sorted Set)은 구현하지 않는다.
- 멀티스레딩/락 같은 동시성 처리는 요구하지 않는다.

## 8. 결과 예시 (Test Case)

아래는 사용자 제공 원문의 참고 예시이며 정답 또는 실제 실행 결과가 아니다. 실제 실행 예시는 달라도 되지만 평가를 위해 최대한 이해하기 쉬운 형태로 개발한다.

### 8.1 실행 예시

```text
mini-redis> CONFIG SET maxmemory 30
OK
mini-redis> SET user:1 "Alice"
OK
mini-redis> SET user:2 "Bob"
OK
mini-redis> SET user:3 "Charlie"
OK

# maxmemory(30) 초과로 LRU(user:1) 제거

mini-redis> GET user:1
(nil)
mini-redis> INFO memory
used_memory:22
maxmemory:30
evicted_keys:1
mini-redis> KEYS
1. "user:2"
2. "user:3"
mini-redis> EXPIRE user:2 3
(integer) 1
mini-redis> TTL user:2
(integer) 2

# (3초 경과 후)

mini-redis> GET user:2
(nil)
mini-redis> TTL user:2
(integer) -2
```

### 8.2 에러 출력 예시

```text
mini-redis> CONFIG SET maxmemory abc
(error) ERR value is not an integer or out of range
mini-redis> GET
(error) ERR wrong number of arguments for 'GET' command
mini-redis> HELLO
(error) ERR unknown command 'HELLO'
```

---

## 저장소 운영 참고 (미션 원문과 구분)

- [공통 AI 운영 지침 AGENTS.md](../AGENTS.md) V1.0.0
- [기존 확정 학습 목차 (10장)](../archive/legacy/README.md)
- [기존 자료 백업](../archive/legacy/)
- [진행 관리](progress.md)
- [미션 Notion 자료](https://app.notion.com/p/aimetalab/5-1-4339bf5712b680ffa5cecea362f0de6b)
- [별도 평가항목 Notion 자료](https://app.notion.com/p/aimetalab/5-1-4339bf5712b680ac84f2cb0cc07f06b1)

미션 분석 → 목차 → 장별 교안 → 장별 실습 → 통합 검증 → 평가 준비 → 슬라이드 → 발표 대본 → 전문가 질문 → 리허설 순서로 진행한다. 확정 목차와 평가 원문은 임의 변경하지 않는다.

### 구현 및 실습 시 유의사항 (보충 설명, 신규 필수 요구사항 아님)

- 원문의 실행 예시는 그대로 보존했다. 다만 4.3.3의 공식에 따라 UTF-8 바이트 수를 계산하면 user:1/Alice = 6+5=11, user:2/Bob = 6+3=9, user:3/Charlie = 6+7=13이다. 세 엔트리 합계는 33바이트이고 user:1을 제거하면 22바이트가 되어 원문의 used_memory 예시와 일치한다.
- 시간에 따라 달라지는 TTL 출력과 만료 여부는 실제 실행 시점에 맞춰 검증한다.
- 필수 명령어 10개와 선택 과제 5종을 구분한다. 요구사항에 없는 네트워크 통신, 영속성, 동시성 처리를 필수 기능으로 확대하지 않는다.
- 이번 문서는 사용자가 제공한 미션 원문을 정리한 것이다. 실제 구현, 테스트 실행, 평가 답변 작성 및 Notion 원문 대조는 이번 작업에서 수행하지 않았다.
