# B5-1 제11장 실습. 선택 과제: 자료구조와 메시징 확장

> 실습 V1.1 · 초판 독립 선택 예제 4/4 PASS (제품 통합 제외). 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/11-optional-data-structures-and-messaging.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 11.1 — 임시 환경 및 선택 모듈

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.8 이상을 확인한다. 실패 시 중단하고 새 임시 폴더에서만 실행한다. 기존 엔진 파일을 변경하지 않는다.

```bash
cat > bonus.py <<'PY'
import shlex


class Array:
    """Manually resized indexed storage."""
    def __init__(self):
        self.data = [None] * 2
        self.size = 0

    def append(self, value):
        if self.size == len(self.data):
            new = [None] * (2 * len(self.data))
            for i in range(self.size):
                new[i] = self.data[i]
            self.data = new
        self.data[self.size] = value
        self.size += 1

    def get(self, i):
        if not 0 <= i < self.size:
            raise IndexError(i)
        return self.data[i]

    def set(self, i, value):
        self.get(i)
        self.data[i] = value

    def remove(self, i):
        value = self.get(i)
        for j in range(i, self.size - 1):
            self.data[j] = self.data[j + 1]
        self.size -= 1
        self.data[self.size] = None
        return value


class Node:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None


def insert(root, value):
    """Unique keys; duplicate insertion leaves the tree unchanged."""
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root


def find(root, value):
    while root is not None and root.value != value:
        root = root.left if value < root.value else root.right
    return root


def delete(root, value):
    if root is None:
        return None
    if value < root.value:
        root.left = delete(root.left, value)
    elif value > root.value:
        root.right = delete(root.right, value)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        successor = root.right
        while successor.left is not None:
            successor = successor.left
        root.value = successor.value
        root.right = delete(root.right, root.value)
    return root


def walk(root, order):
    """Yield values in pre/in/post order or breadth-first order."""
    if root is None:
        return
    if order == 'level':
        queue = Array(); queue.append(root); i = 0
        while i < queue.size:
            node = queue.get(i); i += 1
            yield node.value
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        return
    if order == 'pre': yield root.value
    yield from walk(root.left, order)
    if order == 'in': yield root.value
    yield from walk(root.right, order)
    if order == 'post': yield root.value


class PubSub:
    """Local single-session simulation, no network or persistence."""
    def __init__(self):
        self.subscriptions = Array()

    def subscribe(self, channel, user):
        for i in range(self.subscriptions.size):
            c, u, queue = self.subscriptions.get(i)
            if c == channel and u == user:
                return False
        self.subscriptions.append((channel, user, Array()))
        return True

    def publish(self, channel, message):
        count = 0
        for i in range(self.subscriptions.size):
            c, u, queue = self.subscriptions.get(i)
            if c == channel:
                queue.append(message); count += 1
        return count

    def receive(self, channel, user):
        for i in range(self.subscriptions.size):
            c, u, queue = self.subscriptions.get(i)
            if c == channel and u == user:
                return queue.remove(0) if queue.size else None
        return None

    def execute(self, line):
        try:
            args = shlex.split(line)
        except ValueError:
            return 'Invalid quoting'
        if len(args) != 3:
            return 'Invalid args'
        cmd, channel, value = args
        if cmd.upper() == 'SUBSCRIBE': return self.subscribe(channel, value)
        if cmd.upper() == 'PUBLISH': return self.publish(channel, value)
        if cmd.upper() == 'RECEIVE': return self.receive(channel, value)
        return 'Unknown command'
PY
```

Array는 capacity 두 배 확장, Node와 insert/find/delete는 BST, walk는 순회, PubSub는 구독 및 메시지 큐를 담당한다. 모든 기능은 별도 예제이다. 기본 자료구조를 dict/set/collections로 대체하지 않는다.

## 실습 11.2 — STACK_QUEUE_DEQUE.md 작성 예제

```bash
cat > STACK_QUEUE_DEQUE.md <<'MD'
# Stack, Queue, Deque
- Stack: LIFO. push/pop으로 최근 명령을 먼저 꺼낸다.
- Queue: FIFO. enqueue/dequeue로 먼저 도착한 작업을 처리한다.
- Deque: 양끝 삽입/삭제. 양방향 처리에 활용한다.
- 배열 앞 삭제는 O(n), 연결 리스트 양끝은 적절한 참조가 있으면 O(1).
- Pub/Sub에서는 구독자별 FIFO 큐를 사용한다.
MD
```

공식 문서 제출을 선택하면 실제 학습 내용과 근거를 보완하여 제출 위치에 반영한다. 이 파일은 실습 시 생성하도록 제공하며 현재 저장소 최상위에 별도 파일을 추가하지 않았다.

## 실습 11.3 — 순회 및 BST 시험

```bash
cat > test_bonus.py <<'PY'
import unittest
from bonus import Array, insert, find, delete, walk, PubSub


class BonusTests(unittest.TestCase):
    def tree(self):
        root = None
        for value in (4,2,6,1,3,5,7): root = insert(root,value)
        return root

    def test_array(self):
        a=Array()
        for i in range(5): a.append(i)
        self.assertEqual(len(a.data),8)
        a.set(1,9); self.assertEqual(a.remove(0),0)
        self.assertEqual(a.get(0),9)
        with self.assertRaises(IndexError): a.get(4)

    def test_walk(self):
        r=self.tree()
        for order, expected in (('pre',[4,2,1,3,6,5,7]),('in',[1,2,3,4,5,6,7]),('post',[1,3,2,5,7,6,4]),('level',[4,2,6,1,3,5,7])):
            self.assertEqual(list(walk(r,order)),expected)

    def test_bst(self):
        r=self.tree(); r=insert(r,4)
        self.assertIsNone(find(r,9)); self.assertEqual(find(r,5).value,5)
        for v in (1,2,4): r=delete(r,v)
        self.assertEqual(list(walk(r,'in')),[3,5,6,7])

    def test_pubsub(self):
        p=PubSub(); self.assertTrue(p.execute('SUBSCRIBE news A'))
        self.assertFalse(p.execute('SUBSCRIBE news A'))
        p.execute('SUBSCRIBE news B'); p.execute('SUBSCRIBE other C')
        self.assertEqual(p.execute('PUBLISH news "hello world"'),2)
        p.execute('PUBLISH news next')
        self.assertEqual(p.execute('RECEIVE news A'),'hello world')
        self.assertEqual(p.execute('RECEIVE news A'),'next')
        self.assertEqual(p.execute('RECEIVE news B'),'hello world')
        self.assertIsNone(p.execute('RECEIVE other C'))
PY
python3 -m unittest -v test_bonus
sha256sum bonus.py test_bonus.py
```

실제 결과 2026-12-12, Python 3.13.5 격리 환경: 4/4 PASS. 동적 배열 확장·인덱스 오류, 네 가지 순회, BST 중복/탐색/삭제, Pub/Sub 중복 구독·FIFO·채널 분리를 각각 확인했다.
- bonus.py SHA-256: 5fcdaf47ec29e12cc885a583432c8db64ff257d87c774dd5b31a6464e90bb96d
- test_bonus.py SHA-256: e52f9f9f94b1d17d6ec26755c29f9a9a76c464d226f529bf2fc8a7ac37ab6c4a

## 실습 11.4 — Pub/Sub 수동 재현

```bash
python3 - <<'PY'
from bonus import PubSub
p=PubSub()
for cmd in ('SUBSCRIBE news A','SUBSCRIBE news B','PUBLISH news "hello world"','RECEIVE news A','RECEIVE news B'):
    print(cmd,p.execute(cmd))
PY
```

예상: True, True, 2, hello world, hello world. 실제 수동 출력과 시험 결과를 구분한다. 기존 Mini Redis REPL에 기능을 추가한 것은 아니며 Python 3.8 실제 시험은 미실시이다. 동시성, 네트워크, 메시지 보존 및 구독 해제는 범위 밖이다.

## 사용자 수행 기록

- [ ] 시험 4개 및 순회·메시지 흐름 직접 재현
- [ ] STACK_QUEUE_DEQUE.md 보완
- [ ] E15 및 자료구조 비용 설명
- [ ] 실제 환경·날짜·커밋·출력 및 숙달: NOT_VERIFIED
