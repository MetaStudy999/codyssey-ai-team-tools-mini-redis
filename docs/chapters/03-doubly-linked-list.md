# B5-1 제3장. 이중 연결 리스트 직접 구현

> 교안 V1.1 · 초판 독립 예제 10/10 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다.

[제2장](02-environment-and-engine-design.md) · [미션 원문](../mission.md) · [제3장 실습](../labs/03-doubly-linked-list.md) · [학습 목차](../../README.md#13-장별-따라하기)

## 학습 목표

- 노드의 prev/next/data 및 머리·꼬리의 역할을 설명한다.
- 공식 6개 메서드를 직접 구현하고 빈 리스트·단일·다수 노드를 시험한다.
- 참조 기반 이동과 삭제가 O(1)인 근거를 설명한다.
- LRU와 해시맵을 연계하기 위한 노드 참조 계약을 설명한다.

준비: Python 3.8 이상, 제2장 환경 확인. dict/set/collections로 자료구조를 대체하지 않는다.

## 3.1 prev/next/data 노드와 머리·꼬리 연결

이중 연결 리스트(Doubly Linked List, DLL)는 노드가 앞과 뒤의 노드를 가리키는 자료구조다. 데이터(data)는 저장할 값, prev는 이전 노드, next는 다음 노드다. head는 첫 노드, tail은 마지막 노드다. 예를 들어 LRU에서 head는 가장 최근 사용한 키, tail은 가장 오래 사용하지 않은 키로 설계할 수 있다.

```text
head                              tail
 A       <----------> B <--------> C
prev=None                       next=None
```

불변 조건(Invariant)은 어떤 연산 이후에도 성립해야 하는 조건이다.

- 빈 리스트: head와 tail은 None, size=0.
- 한 노드: head와 tail은 동일한 객체.
- head.prev와 tail.next는 None.
- 인접 노드의 next.prev 및 prev.next는 자기 자신을 가리킨다.
- size는 연결된 노드 수와 같다.

본 예제의 추가 설계인 _owner는 노드가 어느 리스트에 속하는지 나타낸다. 참조로 잘못된 리스트의 노드를 삭제하거나 이미 삭제한 노드를 다시 이동하려는 오류를 O(1) 검사로 막는다. 공식 필드에 더하는 방어적 설계이며 필수 추가 요구는 아니다. 노드의 링크와 소유권은 리스트 메서드에서만 변경한다.

## 3.2 insert_front/insert_back 구현

insert_front는 새 노드를 head 앞에 넣고 기존 head.prev를 새 노드로 바꾼다. 빈 리스트라면 tail도 새 노드가 된다. insert_back은 반대로 tail 뒤에 추가하고 기존 tail.next를 연결한다.

두 메서드는 새 Node 참조를 반환한다. 이 참조를 해시맵의 값에 연결하면 나중에 키를 조회했을 때 해당 LRU 노드의 위치를 다시 탐색할 필요가 없다.

| 입력 | 결과 |
|---|---|
| insert_front(B) | B |
| insert_front(A) | A ↔ B |
| insert_back(C) | A ↔ B ↔ C |

## 3.3 remove_front/remove_back/remove_node 구현

remove_node는 이미 알고 있는 노드의 prev/next만 사용하여 양쪽 연결을 이어 준다. head 또는 tail이면 해당 참조도 변경한다. 단일 노드를 삭제하면 head/tail 모두 None으로 돌아간다. 삭제된 노드의 링크와 소유권을 제거해 재사용 오류를 검출한다.

remove_front/back은 각각 head/tail을 remove_node에 넘긴다. 본 예제는 삭제된 data를 반환하고 빈 리스트에서는 None을 반환한다. None을 실제 데이터로 사용하면 빈 반환값과 구분이 필요하므로 이후 엔진 계약에서 확인한다. 다른 리스트 노드나 이미 제거한 노드는 ValueError 처리한다.

```text
삭제 전: A <-> B <-> C
삭제 후: A <-------> C
B.prev = B.next = None
```

## 3.4 move_to_front와 O(1) 연산 검증

move_to_front는 기존 노드를 분리한 후 head 앞에 다시 연결한다. 이미 head이면 아무 것도 바꾸지 않는다. 노드 객체는 유지하고 size도 변하지 않는다. 따라서 해시맵의 노드 참조를 새로 갱신할 필요가 없다.

| 연산 | 시간복잡도 | 조건 |
|---|---|---|
| insert_front/back | O(1) | 고정 수 연결 변경 |
| remove_front/back | O(1) | head/tail 참조 유지 |
| remove_node | O(1) | 노드 참조가 주어짐 |
| move_to_front | O(1) | 노드 참조가 주어짐 |
| 값으로 노드 찾기 | O(n) 가능 | 별도 검색이 필요한 경우 |

O(1)은 데이터 수가 늘어도 주요 링크 갱신 횟수가 일정하다는 뜻이다. 시험 코드의 리스트 순회는 연결 상태를 확인하기 위한 별도 O(n) 검사이고 실제 메서드 안에서 수행하지 않는다. 전체 LRU의 O(1)은 해시맵 평균 조회와 결합했을 때의 성질이며 충돌·확장 등 최악 비용은 따로 설명한다.

**노드 이동 예시(E06·E11):** head(최근) a ⇄ b tail(오래됨)에서 insert_back(c)는 a ⇄ b ⇄ c, remove_back()은 다시 a ⇄ b, b의 노드 참조로 move_to_front(b)를 실행하면 b ⇄ a가 된다. insert_front/insert_back/remove_front/remove_back/remove_node/move_to_front의 여섯 연산은 머리·꼬리 또는 이미 확보한 노드 참조 및 양옆 링크만 바꾸므로 O(1)이다. 값을 찾기 위해 전체 리스트를 순회하면 O(n)이므로 해시맵이 필요하다.

## 평가 연결

[B5-1-E06](../evaluation/EVALUATION_GUIDE.md#b5-1-e06) 핵심: 노드 3필드 및 6개 O(1) 메서드. [E02](../evaluation/EVALUATION_GUIDE.md#b5-1-e02), [E08](../evaluation/EVALUATION_GUIDE.md#b5-1-e08), [E10](../evaluation/EVALUATION_GUIDE.md#b5-1-e10), [E11](../evaluation/EVALUATION_GUIDE.md#b5-1-e11), [E15](../evaluation/EVALUATION_GUIDE.md#b5-1-e15), [E16](../evaluation/EVALUATION_GUIDE.md#b5-1-e16)는 후속 연계다.

[실습](../labs/03-doubly-linked-list.md)의 코드·단위 시험·구조 검토를 설명 근거 후보로 사용한다. 초판 독립 예제 10건은 격리 Python 3.13.5에서 통과했다. 현행 통합 엔진·LRU·해시맵 연계도 회귀 시험으로 검증했다. 실제 사용자 재현 및 공식 재평가는 별도 미확인이다.

## 이해 확인

1. head/tail이 왜 필요한가? — 양 끝 연산에서 탐색을 없앤다.
2. 삭제할 값만 알고 노드 참조는 모르면 O(1)인가? — 아니다. 검색 비용이 필요할 수 있다.
3. move_to_front가 size를 바꾸는가? — 아니다. 같은 노드의 위치만 바꾼다.
4. _owner를 왜 사용하는가? — 다른 리스트 또는 삭제된 노드 참조를 상수 시간에 검출하기 위해서다.
5. 전체 LRU 구현이 끝났는가? — 아니다. 해시맵과 엔진 연계가 남았다.

## 다음 장

제4장. 해시맵 직접 구현. 먼저 제3장 실습의 10개 시험을 본인이 재현하고 양방향 연결을 그림으로 설명한다.
