# B5-1 제3장 실습. 이중 연결 리스트 직접 구현

> 실습 V1.1 · 초판 독립 예제 10/10 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/03-doubly-linked-list.md) · [평가 E06](../evaluation/EVALUATION_GUIDE.md#b5-1-e06) · [추적표](../evaluation/traceability.md)

**준비:** Python 3.8 이상, Bash, Git. 본 문서는 복사 가능한 완전한 독립 모듈을 제공한다. 아직 저장소의 활성 제품 코드로 통합하지 않으며 작업은 새 임시 폴더에서 수행한다.

## 실습 3.1 — 독립 실습 폴더

```bash
python3 --version
work=$(mktemp -d)
printf 'Practice workspace: %s\n' "$work"
cd "$work"
```

mktemp -d는 다른 파일을 덮어쓰지 않는 고유 폴더를 만든다. cd는 작업 폴더를 바꾼다. 실패 시 중단한다.

## 실습 3.2 — 노드 및 삽입·삭제·이동 메서드 작성

다음 Bash 블록 전체를 임시 폴더에서 복사한다. cat의 heredoc은 PY 구분자까지의 내용을 파일에 기록한다. 이미 같은 이름의 파일이 있는 경우 덮어쓰지 말고 새로운 임시 폴더를 사용한다.

```bash
cat > linked_list.py <<'PY'
class Node:
    """One list node; ownership allows constant-time membership checks."""
    __slots__ = ('data', 'prev', 'next', '_owner')

    def __init__(self, data):
        self.data = data
        self.prev = self.next = self._owner = None


class DoublyLinkedList:
    """Head is most recent; tail is least recent when used for LRU."""
    def __init__(self):
        self.head = self.tail = None
        self.size = 0

    def _attach_front(self, node):
        node.prev, node.next = None, self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node

    def _detach(self, node):
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
        node.prev = node.next = None

    def _require_owned(self, node):
        if not isinstance(node, Node) or node._owner is not self:
            raise ValueError('node does not belong to this list')

    def insert_front(self, data):
        """Insert data at the head and return its node reference."""
        node = Node(data)
        self._attach_front(node)
        node._owner = self
        self.size += 1
        return node

    def insert_back(self, data):
        """Insert data at the tail and return its node reference."""
        node = Node(data)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        node._owner = self
        self.size += 1
        return node

    def remove_front(self):
        """Return removed data, or None when empty."""
        return None if self.head is None else self.remove_node(self.head)

    def remove_back(self):
        """Return removed data, or None when empty."""
        return None if self.tail is None else self.remove_node(self.tail)

    def remove_node(self, node):
        """Remove a known owned node in O(1); reject foreign/stale nodes."""
        self._require_owned(node)
        self._detach(node)
        node._owner = None
        self.size -= 1
        return node.data

    def move_to_front(self, node):
        """Move an existing owned node without changing size or identity."""
        self._require_owned(node)
        if node is not self.head:
            self._detach(node)
            self._attach_front(node)
        return node
PY
```

코드 설명: Node의 __slots__는 필드를 제한한다. _attach_front는 머리에 연결하고 _detach는 양쪽 이웃을 연결한다. _require_owned는 소유권을 검사한다. insert 메서드는 참조를 반환하며 remove_node는 데이터를 반환하고 size를 감소시킨다. move_to_front는 같은 노드를 재연결하므로 size를 변경하지 않는다. 실제 구현에 dict/set/collections를 사용하지 않는다.

## 실습 3.3 — 정상·경계·실패 시험 작성

```bash
cat > test_linked_list.py <<'PY'
import unittest
from linked_list import DoublyLinkedList


def verify(lst, expected):
    """Test-only linear walk; never used by O(1) production operations."""
    values = []
    node, previous = lst.head, None
    for _ in range(lst.size):
        assert node is not None and node.prev is previous
        assert node._owner is lst
        values.append(node.data)
        previous, node = node, node.next
    assert node is None and previous is lst.tail
    assert values == expected and len(expected) == lst.size
    node, following = lst.tail, None
    for _ in range(lst.size):
        assert node is not None and node.next is following
        following, node = node, node.prev
    assert node is None and following is lst.head


class ListTests(unittest.TestCase):
    def setUp(self):
        self.lst = DoublyLinkedList()

    def test_empty(self):
        self.assertIsNone(self.lst.remove_front())
        self.assertIsNone(self.lst.remove_back())
        verify(self.lst, [])

    def test_single_front(self):
        a = self.lst.insert_front('A')
        self.assertIs(self.lst.head, a)
        self.assertIs(self.lst.tail, a)
        self.assertEqual(self.lst.remove_back(), 'A')
        verify(self.lst, [])

    def test_single_back(self):
        self.lst.insert_back('A')
        self.assertEqual(self.lst.remove_front(), 'A')
        verify(self.lst, [])

    def test_insert_both(self):
        self.lst.insert_front('B')
        self.lst.insert_front('A')
        self.lst.insert_back('C')
        verify(self.lst, ['A', 'B', 'C'])

    def test_remove_middle(self):
        self.lst.insert_back('A')
        b = self.lst.insert_back('B')
        self.lst.insert_back('C')
        self.assertEqual(self.lst.remove_node(b), 'B')
        self.assertIsNone(b.prev)
        self.assertIsNone(b.next)
        verify(self.lst, ['A', 'C'])

    def test_remove_ends(self):
        for value in ('A', 'B', 'C'):
            self.lst.insert_back(value)
        self.assertEqual(self.lst.remove_front(), 'A')
        self.assertEqual(self.lst.remove_back(), 'C')
        verify(self.lst, ['B'])

    def test_move_middle(self):
        self.lst.insert_back('A')
        b = self.lst.insert_back('B')
        self.lst.insert_back('C')
        self.assertIs(self.lst.move_to_front(b), b)
        verify(self.lst, ['B', 'A', 'C'])

    def test_move_tail_and_head(self):
        self.lst.insert_back('A')
        b = self.lst.insert_back('B')
        self.lst.move_to_front(b)
        self.lst.move_to_front(b)
        verify(self.lst, ['B', 'A'])

    def test_foreign_and_stale(self):
        other = DoublyLinkedList()
        foreign = other.insert_back('X')
        with self.assertRaises(ValueError):
            self.lst.remove_node(foreign)
        local = self.lst.insert_back('Y')
        self.lst.remove_node(local)
        with self.assertRaises(ValueError):
            self.lst.move_to_front(local)
        verify(self.lst, [])
        verify(other, ['X'])

    def test_duplicate_values(self):
        a = self.lst.insert_back('same')
        b = self.lst.insert_back('same')
        self.lst.remove_node(a)
        self.assertIs(self.lst.head, b)
        verify(self.lst, ['same'])


if __name__ == '__main__':
    unittest.main()
PY
```

unittest는 Python의 표준 단위 시험 도구다. verify는 시험 전용 순회이며 실제 O(1) 메서드에 포함되지 않는다. assertIs는 객체 동일성, assertEqual은 값 비교, assertRaises는 예상 예외 검증이다.

## 실습 3.4 — 실행 및 O(1) 근거 확인

```bash
python3 -m unittest -v test_linked_list
sha256sum linked_list.py test_linked_list.py
```

예상: Ran 10 tests 및 OK. 실제로 다음 시험을 검증한다.

| 시험 | 성공 조건 |
|---|---|
| empty/single_front/single_back | 빈·단일 노드 head/tail/size 일관성 |
| insert_both | 앞뒤 삽입 및 양방향 링크 |
| remove_middle/remove_ends | 중간 및 양 끝 삭제 |
| move_middle/move_tail_and_head | 이동·객체 동일성·크기 유지 |
| foreign_and_stale | 잘못된 노드 예외 |
| duplicate_values | 동일 값이라도 노드 참조로 정확한 제거 |

O(1) 검토: insert/remove/move 메서드 및 호출되는 보조 함수에는 전체 리스트 순회가 없다. 고정 수의 참조 변경과 소유권 검사만 수행한다. 이 설명은 알고리즘 구조 분석이며 실행 시간 벤치마크가 아니다.

### 독립 예제 검증 기록

- 2026-12-12, 별도 컨테이너의 Python 3.13.5.
- 명령: python3 -m unittest -v test_linked_list test_repository (두 미션의 독립 시험을 함께 실행).
- 실제 결과: 이 미션의 10개 시험 모두 ok, 합산 19개 시험 OK.
- SHA-256: linked_list.py 190b9cec8449ac4ac075a332f43d881844f21b84f35238d570b3d114e5817517
- SHA-256: test_linked_list.py 744a0ef6f3fbc8878128e5540ac0b6fc8f8ae532e4eab2cfdef8780b58189d9c
- 초판 예제의 Python 3.8 실제 실행 및 사용자 환경 재현은 미검증. 이 결과는 문서 예제의 시험이며 실제 CLI·LRU·TTL 통합 결과가 아니다.

오류 대응: ModuleNotFoundError라면 두 파일이 같은 임시 폴더에 있는지 확인한다. AssertionError는 출력과 링크 갱신 순서를 비교한다. foreign/stale ValueError는 소유권 조건을 확인한다. 실제 미션 코드로 옮길 때는 후속 장에서 승인된 모듈 구조와 계약에 맞춰 통합한다.

## 실습 완료 및 실제 사용자 기록

- [ ] 6개 메서드의 입력과 출력을 설명한다.
- [ ] 독립 시험 10개를 직접 실행하고 실제 출력을 기록한다.
- [ ] head/tail/size 및 양방향 연결을 손으로 그린다.
- [ ] E06 답변·근거·재현을 본인이 설명한다.

| 항목 | 값 |
|---|---|
| 사용자 실행 날짜·Python·Git 커밋 | 미기록 |
| 사용자 실행 출력 | 미실행 |
| 사용자 재현·숙달 | NOT_VERIFIED |
| 현행 제품 전체 통합 | 기준 CI 80/80 PASS |

실습 후 원래 저장소로 이동하고 본인이 생성한 임시 폴더를 확인하여 정리한다.
