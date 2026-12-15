# B5-1 제6장 실습. String 저장 엔진과 기본 명령어

> 실습 V1.1 · 초판 독립 예제 8/8 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/06-string-engine-and-commands.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 6.1 — 독립 작업 환경 및 의존 코드 준비

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
printf 'Practice workspace: %s\n' "$work"
```

Python 3.8 이상, 새 임시 폴더에서만 수행한다. 실패 시 중단한다. 제3~5장과 동일한 세 자료구조를 작성한다.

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
cat > hash_map.py <<'PY'
class Entry:
    def __init__(self, key, value, next_entry=None):
        self.key, self.value, self.next = key, value, next_entry


class HashMap:
    """String-key map with separate chaining and a 0.75 load limit."""
    def __init__(self, capacity=4):
        if capacity < 1:
            raise ValueError('positive capacity required')
        self.buckets = [None] * capacity
        self.count = 0

    def _hash(self, key):
        h = 0
        for byte in key.encode('utf-8'):
            h = (31 * h + byte) & 0xffffffff
        return h

    def _index(self, key):
        return self._hash(key) % len(self.buckets)

    def _find(self, key):
        node = self.buckets[self._index(key)]
        while node is not None:
            if node.key == key:
                return node
            node = node.next
        return None

    def put(self, key, value):
        node = self._find(key)
        if node is not None:
            node.value = value
            return
        index = self._index(key)
        self.buckets[index] = Entry(key, value, self.buckets[index])
        self.count += 1
        if self.count * 4 > len(self.buckets) * 3:
            self._resize()

    def _resize(self):
        old = self.buckets
        self.buckets = [None] * (2 * len(old))
        for head in old:
            node = head
            while node is not None:
                following = node.next
                index = self._index(node.key)
                node.next = self.buckets[index]
                self.buckets[index] = node
                node = following

    def get(self, key):
        node = self._find(key)
        return None if node is None else node.value

    def contains(self, key):
        return self._find(key) is not None

    def remove(self, key):
        index = self._index(key)
        node, prev = self.buckets[index], None
        while node is not None:
            if node.key == key:
                if prev is None:
                    self.buckets[index] = node.next
                else:
                    prev.next = node.next
                node.next = None
                self.count -= 1
                return True
            prev, node = node, node.next
        return False

    def keys(self):
        result = [None] * self.count
        i = 0
        for head in self.buckets:
            node = head
            while node is not None:
                result[i] = node.key
                i += 1
                node = node.next
        return result

    def size(self):
        return self.count
PY
cat > min_heap.py <<'PY'
class MinHeap:
    """Array heap for (expire_at, key) pairs, with manual growth."""
    def __init__(self):
        self._items = [None] * 4
        self._size = 0

    def size(self):
        return self._size

    def peek(self):
        return self._items[0] if self._size else None

    def push(self, item):
        if self._size == len(self._items):
            larger = [None] * (2 * len(self._items))
            for i in range(self._size):
                larger[i] = self._items[i]
            self._items = larger
        i = self._size
        self._items[i] = item
        self._size += 1
        self._heapify_up(i)

    def pop(self):
        if not self._size:
            return None
        result = self._items[0]
        self._size -= 1
        last = self._items[self._size]
        self._items[self._size] = None
        if self._size:
            self._items[0] = last
            self._heapify_down(0)
        return result

    def _heapify_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self._items[parent] <= self._items[i]:
                break
            self._items[parent], self._items[i] = self._items[i], self._items[parent]
            i = parent

    def _heapify_down(self, i):
        while 2 * i + 1 < self._size:
            child = 2 * i + 1
            right = child + 1
            if right < self._size and self._items[right] < self._items[child]:
                child = right
            if self._items[i] <= self._items[child]:
                break
            self._items[i], self._items[child] = self._items[child], self._items[i]
            i = child
PY
```

## 실습 6.2 — 엔진과 명령 처리

```bash
cat > engine.py <<'PY'
import json
import shlex
import time
from hash_map import HashMap
from linked_list import DoublyLinkedList
from min_heap import MinHeap


class Entry:
    def __init__(self, value, node):
        self.value = value
        self.node = node
        self.expires = None


class Engine:
    """Chapter 6 string commands; memory limits and public TTL follow."""
    def __init__(self, clock=time.monotonic):
        self.data = HashMap()
        self.lru = DoublyLinkedList()
        self.heap = MinHeap()
        self.clock = clock

    def _delete(self, key):
        entry = self.data.get(key)
        if entry is None:
            return 0
        entry.expires = None
        self.lru.remove_node(entry.node)
        self.data.remove(key)
        return 1

    def _purge(self):
        now = self.clock()
        while self.heap.size() and self.heap.peek()[0] <= now:
            expires, key = self.heap.pop()
            entry = self.data.get(key)
            if entry is not None and entry.expires == expires:
                self._delete(key)

    def schedule_for_test(self, key, expires):
        """Internal fixture only, not the public EXPIRE command."""
        self._purge()
        entry = self.data.get(key)
        if entry is None:
            return False
        entry.expires = expires
        self.heap.push((expires, key))
        return True

    def execute(self, line):
        try:
            args = shlex.split(line)
        except ValueError:
            return '(error) ERR invalid quoting'
        if not args:
            return '(error) ERR empty command'
        cmd = args[0].upper()
        counts = (('SET', 3), ('GET', 2), ('DEL', 2), ('EXISTS', 2), ('DBSIZE', 1), ('KEYS', 1))
        count = None
        for name, n in counts:
            if name == cmd:
                count = n
                break
        if count is None:
            return "(error) ERR unknown command '" + cmd + "'"
        if len(args) != count:
            return "(error) ERR wrong number of arguments for '" + cmd + "' command"
        self._purge()
        if cmd == 'DBSIZE':
            return f'(integer) {self.data.size()}'
        if cmd == 'KEYS':
            keys = self.data.keys()
            return '\n'.join(json.dumps(k, ensure_ascii=False) for k in keys) if keys else '(empty array)'
        key = args[1]
        entry = self.data.get(key)
        if cmd == 'SET':
            if entry is None:
                self.data.put(key, Entry(args[2], self.lru.insert_front(key)))
            else:
                entry.value, entry.expires = args[2], None
                self.lru.move_to_front(entry.node)
            return 'OK'
        if cmd == 'GET':
            if entry is None:
                return '(nil)'
            self.lru.move_to_front(entry.node)
            return json.dumps(entry.value, ensure_ascii=False)
        if cmd == 'DEL':
            return f'(integer) {self._delete(key)}'
        return f'(integer) {int(entry is not None)}'
PY
```

Entry는 값·노드·만료를 연결한다. _purge는 현재 시각 이하의 힙 항목을 꺼내 실제 엔트리 상태와 대조한다. _delete는 모든 유효 상태를 제거한다. execute는 명령명·인자 수를 확인하고 성공 SET/GET 시만 리스트 앞을 갱신한다. 시험용 시계와 만료 설정은 공개 명령이 아니다.

## 실습 6.3 — 단위 시험

```bash
cat > test_engine.py <<'PY'
import unittest
from engine import Engine

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.now = 10
        self.e = Engine(lambda: self.now)
        self.cmd = self.e.execute
    def test_basic(self):
        self.assertEqual(self.cmd('SET a "hello world"'), 'OK')
        self.assertEqual(self.cmd('GET a'), '"hello world"')
        self.assertEqual(self.cmd('EXISTS a'), '(integer) 1')
        self.assertEqual(self.cmd('DBSIZE'), '(integer) 1')
        self.assertEqual(self.cmd('KEYS'), '"a"')
        self.assertEqual(self.cmd('DEL a'), '(integer) 1')
        self.assertEqual(self.cmd('GET a'), '(nil)')
    def test_missing(self):
        self.assertEqual(self.cmd('DEL x'), '(integer) 0')
        self.assertEqual(self.cmd('EXISTS x'), '(integer) 0')
        self.assertEqual(self.cmd('KEYS'), '(empty array)')
    def test_lru(self):
        self.cmd('SET a x'); self.cmd('SET b y'); self.cmd('GET a')
        self.assertEqual(self.e.lru.head.data, 'a')
        self.cmd('EXISTS b'); self.cmd('GET missing')
        self.assertEqual(self.e.lru.head.data, 'a')
        self.cmd('SET b z'); self.assertEqual(self.e.lru.head.data, 'b')
    def test_expired(self):
        self.cmd('SET a x'); self.e.schedule_for_test('a', 11)
        self.now = 11
        self.assertEqual(self.cmd('GET a'), '(nil)')
        self.assertEqual(self.e.lru.size, 0)
    def test_overwrite(self):
        self.cmd('SET a x'); self.e.schedule_for_test('a', 11)
        self.cmd('SET a y'); self.now = 12
        self.assertEqual(self.cmd('GET a'), '"y"')
    def test_reinsert(self):
        self.cmd('SET a x'); self.e.schedule_for_test('a', 11)
        self.cmd('DEL a'); self.cmd('SET a z'); self.now = 12
        self.assertEqual(self.cmd('GET a'), '"z"')
    def test_reschedule(self):
        self.cmd('SET a x'); self.e.schedule_for_test('a', 11)
        self.e.schedule_for_test('a', 20); self.now = 12
        self.assertEqual(self.cmd('DBSIZE'), '(integer) 1')
        self.now = 20; self.assertEqual(self.cmd('KEYS'), '(empty array)')
    def test_errors(self):
        for line in ('GET', 'SET a', 'BOGUS', 'SET a "'):
            self.assertTrue(self.cmd(line).startswith('(error)'))
        self.assertEqual(self.cmd('DBSIZE'), '(integer) 0')
PY
python3 -m unittest -v test_engine
sha256sum linked_list.py hash_map.py min_heap.py engine.py test_engine.py
```

시험 항목: 6개 기본 명령, 없는 키, LRU 순서, 만료 경계, 덮어쓰기, 삭제 후 재삽입, 만료 재설정, 잘못된 인자/명령/따옴표. 예상: Ran 8 tests, OK. 실제 시험은 아래와 같이 기록되었다.

## 실습 6.4 — 명령 재현

```bash
python3 - <<'PY'
from engine import Engine
e = Engine()
for line in ('SET a "hello world"', 'GET a', 'EXISTS a', 'DBSIZE', 'KEYS', 'DEL a', 'GET a'):
    print(line, '=>', e.execute(line))
PY
```

기대: OK, "hello world", (integer) 1, (integer) 1, "a", (integer) 1, (nil). CLI 진입점은 후속 장에서 작성한다. ModuleNotFoundError이면 동일 폴더의 세 자료구조 파일을 확인한다.

### 실제 독립 검증 기록

2026-12-12, 별도 컨테이너 Python 3.13.5, python -m unittest -v test_engine: 8/8 PASS.
- linked_list.py SHA-256: 190b9cec8449ac4ac075a332f43d881844f21b84f35238d570b3d114e5817517
- hash_map.py SHA-256: 957f249df1feff84f2bf1b62bc808371da7e7d01090c6e9a42f5a06de1dcfe5d
- min_heap.py SHA-256: a9fb979d3455aaa8ce436eaca6301f20037e7f4a0fa1416ffa427c874afbcd22
- engine.py SHA-256: 0665cbf25d87dc599b2ae7e102f428e121c42b310ebf1169e7757e8ed7ea48a4
- test_engine.py SHA-256: 493059beceb85ae0a92ee322b7fa2464135a114a11092835918d651d10c00939

초판 독립 예제의 Python 3.8 및 사용자 직접 수행은 미검증이고 본 예제는 메모리 제한·공개 TTL·전체 CLI 통합 전 단계이다. 현행 제품은 통합 PASS.

## 실제 사용자 수행 기록

- [ ] 8개 시험 직접 실행
- [ ] E01/E14를 코드 및 근거로 설명
- [ ] 환경·커밋·날짜·출력 기록: 미기록
- [ ] 실제 사용자 숙달: NOT_VERIFIED (현행 통합 PASS)

본인이 만든 임시 폴더만 확인하여 정리한다.
