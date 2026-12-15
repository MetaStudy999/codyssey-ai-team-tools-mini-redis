# B5-1 제7장 실습. 메모리 제한과 LRU 자동 제거

> 실습 V1.1 · 초판 독립 예제 10/10 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/07-memory-limit-and-lru.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 7.1 — 독립 작업 공간과 제6장 의존 코드

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.8 이상 필요. 새 임시 폴더만 사용한다. 아래는 제6장과 동일한 네 모듈이다.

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

## 실습 7.2 — 메모리 엔진 구현

```bash
cat > memory_engine.py <<'PY'
import shlex
from engine import Engine, Entry


class MemoryEngine(Engine):
    """Track logical UTF-8 bytes and evict the least recently used key."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.used_memory = 0
        self.maxmemory = 0
        self.evicted_keys = 0

    @staticmethod
    def entry_bytes(key, value):
        return len(key.encode('utf-8')) + len(value.encode('utf-8'))

    def _delete(self, key):
        entry = self.data.get(key)
        if entry is None:
            return 0
        size = self.entry_bytes(key, entry.value)
        removed = super()._delete(key)
        self.used_memory -= size
        return removed

    def _evict(self):
        while self.maxmemory and self.used_memory > self.maxmemory:
            key = self.lru.tail.data
            self._delete(key)
            self.evicted_keys += 1

    def _set(self, key, value):
        self._purge()
        size = self.entry_bytes(key, value)
        if self.maxmemory and size > self.maxmemory:
            return "(error) OOM command not allowed when used_memory > 'maxmemory'"
        entry = self.data.get(key)
        if entry is None:
            self.data.put(key, Entry(value, self.lru.insert_front(key)))
        else:
            self.used_memory -= self.entry_bytes(key, entry.value)
            entry.value, entry.expires = value, None
            self.lru.move_to_front(entry.node)
        self.used_memory += size
        self._evict()
        return 'OK'

    def execute(self, line):
        try:
            args = shlex.split(line)
        except ValueError:
            return super().execute(line)
        if not args:
            return super().execute(line)
        cmd = args[0].upper()
        if cmd == 'SET' and len(args) == 3:
            return self._set(args[1], args[2])
        if cmd == 'CONFIG' and len(args) == 4 and args[1].upper() == 'SET' and args[2].lower() == 'maxmemory':
            try:
                if not args[3].isascii() or not args[3].isdecimal():
                    raise ValueError()
                limit = int(args[3])
            except ValueError:
                return '(error) ERR value is not an integer or out of range'
            self._purge()
            self.maxmemory = limit
            self._evict()
            return 'OK'
        if cmd == 'INFO' and len(args) == 2 and args[1].lower() == 'memory':
            self._purge()
            return f'used_memory:{self.used_memory}\nmaxmemory:{self.maxmemory}\nevicted_keys:{self.evicted_keys}'
        if cmd in ('CONFIG', 'INFO'):
            return "(error) ERR wrong number of arguments for '" + cmd + "' command"
        return super().execute(line)
PY
```

entry_bytes는 공식 UTF-8 길이, _delete는 기존 삭제에 사용량 차감을 추가한다. _evict는 초과하는 동안 가장 오래된 키를 제거한다. _set은 단일 엔트리 크기를 먼저 검증한다. 상속을 사용해 제6장 GET/DEL/EXISTS/DBSIZE/KEYS를 유지한다. 공개 EXPIRE/TTL은 다음 장이다.

## 실습 7.3 — 단위 시험

```bash
cat > test_memory_engine.py <<'PY'
import unittest
from memory_engine import MemoryEngine


class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.now = 10
        self.e = MemoryEngine(lambda: self.now)
        self.c = self.e.execute
    def test_original_example(self):
        self.c('CONFIG SET maxmemory 30')
        for line in ('SET user:1 Alice', 'SET user:2 Bob', 'SET user:3 Charlie'):
            self.assertEqual(self.c(line), 'OK')
        self.assertEqual(self.c('GET user:1'), '(nil)')
        self.assertEqual(self.c('INFO memory'), 'used_memory:22\nmaxmemory:30\nevicted_keys:1')
    def test_unicode(self):
        self.c('SET 한 값')
        self.assertEqual(self.e.used_memory, 6)
    def test_equal_limit(self):
        self.c('CONFIG SET maxmemory 2'); self.c('SET a x')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (2, 0))
    def test_lru_touch(self):
        self.c('CONFIG SET maxmemory 4')
        self.c('SET a x'); self.c('SET b y'); self.c('GET a'); self.c('SET c z')
        self.assertEqual(self.c('GET b'), '(nil)')
        self.assertEqual(self.c('GET a'), '"x"')
    def test_oom_preserves_value(self):
        self.c('CONFIG SET maxmemory 2'); self.c('SET a x')
        self.assertTrue(self.c('SET a long').startswith('(error) OOM'))
        self.assertEqual(self.c('GET a'), '"x"')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (2, 0))
    def test_overwrite_delete(self):
        self.c('SET a xx'); self.c('SET a y')
        self.assertEqual(self.e.used_memory, 2)
        self.c('DEL a'); self.assertEqual(self.e.used_memory, 0)
    def test_expiry_not_eviction(self):
        self.c('SET a x'); self.e.schedule_for_test('a', 11); self.now = 11
        self.assertEqual(self.c('GET a'), '(nil)')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (0, 0))
    def test_shrink(self):
        self.c('SET a x'); self.c('SET b y'); self.c('CONFIG SET maxmemory 1')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (0, 2))
    def test_unlimited(self):
        self.c('CONFIG SET maxmemory 0'); self.c('SET a long')
        self.assertEqual(self.e.used_memory, 5)
    def test_invalid_limit(self):
        for value in ('-1', 'abc', '1.5'):
            self.assertTrue(self.c('CONFIG SET maxmemory '+value).startswith('(error)'))
        self.assertEqual(self.e.maxmemory, 0)
PY
python3 -m unittest -v test_memory_engine
sha256sum linked_list.py hash_map.py min_heap.py engine.py memory_engine.py test_memory_engine.py
```

10건: 원문 예시, 한글 바이트, 동일 한도, LRU 접촉, OOM 기존 값 보존, 덮어쓰기·삭제, 만료 제외, 한도 축소, 무제한, 잘못된 정수. 기대: Ran 10 tests, OK.

## 실습 7.4 — 원문 예제 재현

```bash
python3 - <<'PY'
from memory_engine import MemoryEngine
e = MemoryEngine()
for cmd in ('CONFIG SET maxmemory 30','SET user:1 Alice','SET user:2 Bob',
            'SET user:3 Charlie','GET user:1','INFO memory'):
    print(cmd, '=>', e.execute(cmd))
PY
```

기대: 네 설정/저장 명령 OK, GET (nil), INFO 22/30/1. 실제 시험에서 해당 값이 일치했다. 이 예제는 OS 메모리 부하를 만들지 않는다.

### 실제 독립 검증 기록

2026-12-12, 격리 컨테이너 Python 3.13.5, python -m unittest -v test_memory_engine: 10/10 PASS.
- linked_list.py SHA-256: 190b9cec8449ac4ac075a332f43d881844f21b84f35238d570b3d114e5817517
- hash_map.py SHA-256: 957f249df1feff84f2bf1b62bc808371da7e7d01090c6e9a42f5a06de1dcfe5d
- min_heap.py SHA-256: a9fb979d3455aaa8ce436eaca6301f20037e7f4a0fa1416ffa427c874afbcd22
- engine.py SHA-256: 0665cbf25d87dc599b2ae7e102f428e121c42b310ebf1169e7757e8ed7ea48a4
- memory_engine.py SHA-256: 37f5647f753e5e114d7b68c7f9ce2040d1cbc1dee8291865e3fc7c39b39abfe3
- test_memory_engine.py SHA-256: de8788325ccd47a6bb8d89d2cc624742a5221754db653d18c589043b6643fbc1

초판 독립 예제의 Python 3.8 및 사용자 재현은 미검증. 현행 제품의 전체 CLI는 PASS. 실제 사용량이 어긋나면 키/값 길이와 삭제 경로를 확인한다.

## 사용자 수행 기록

- [ ] 10개 시험 및 원문 예제 직접 실행
- [ ] E02/E03/E13 설명·코드·재현
- [ ] 환경·날짜·커밋·실제 출력 기록
- [ ] 사용자 숙달: NOT_VERIFIED (현행 통합 PASS)
