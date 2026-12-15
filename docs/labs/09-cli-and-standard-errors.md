# B5-1 제9장 실습. CLI와 표준 오류 처리

> 실습 V1.1 · 초판 REPL 예제 10/10 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/09-cli-and-standard-errors.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 9.1 — 앞 장 코드 및 임시 폴더

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.8 이상인지 확인하고 이동 실패 시 중단한다. 제8장과 동일한 여섯 모듈을 새 폴더에 작성한다. 기존 제품 파일은 변경하지 않는다.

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
cat > ttl_engine.py <<'PY'
import math
import re
import shlex
from memory_engine import MemoryEngine


class TTLEngine(MemoryEngine):
    """Public EXPIRE and TTL, preserving the previous engine's deletion path."""
    def execute(self, line):
        try:
            args = shlex.split(line)
        except ValueError:
            return super().execute(line)
        if not args or args[0].upper() not in ('EXPIRE', 'TTL'):
            return super().execute(line)
        cmd = args[0].upper()
        if len(args) != (3 if cmd == 'EXPIRE' else 2):
            return "(error) ERR wrong number of arguments for '" + cmd + "' command"
        if cmd == 'EXPIRE':
            try:
                if not re.fullmatch(r'[+-]?[0-9]+', args[2]):
                    raise ValueError()
                seconds = int(args[2])
                if not -(2**63) <= seconds <= 2**63-1:
                    raise ValueError()
            except ValueError:
                return '(error) ERR value is not an integer or out of range'
        self._purge()
        key = args[1]
        entry = self.data.get(key)
        if cmd == 'EXPIRE':
            if entry is None:
                return '(integer) 0'
            if seconds <= 0:
                self._delete(key)
            else:
                entry.expires = self.clock() + seconds
                self.heap.push((entry.expires, key))
            return '(integer) 1'
        if entry is None:
            return '(integer) -2'
        if entry.expires is None:
            return '(integer) -1'
        remaining = entry.expires - self.clock()
        if remaining <= 0:
            self._delete(key)
            return '(integer) -2'
        return f'(integer) {math.ceil(remaining)}'
PY
```

## 실습 9.2 — 실행 진입점

```bash
cat > main.py <<'PY'
from ttl_engine import TTLEngine


def repl(engine=None, reader=input, writer=print):
    """Keep one engine per session; EOF and Ctrl+C end the session."""
    engine = TTLEngine() if engine is None else engine
    while True:
        try:
            line = reader('mini-redis> ')
        except (EOFError, KeyboardInterrupt):
            break
        if not line.strip():
            continue
        if line.strip().lower() in ('exit', 'quit'):
            break
        writer(engine.execute(line))


if __name__ == '__main__':
    repl()
PY
```

repl은 하나의 TTLEngine을 유지한다. reader는 프롬프트와 입력, writer는 결과 출력이다. 모듈을 import할 때 자동 실행하지 않도록 __name__ 조건을 사용한다.

## 실습 9.3 — 정상·실패·종료 시험

```bash
cat > test_repl.py <<'PY'
import unittest
from main import repl
from ttl_engine import TTLEngine


class ReplTests(unittest.TestCase):
    def run_lines(self, lines, end=EOFError):
        values = iter(lines)
        out, prompts = [], []
        def reader(prompt):
            prompts.append(prompt)
            try:
                return next(values)
            except StopIteration:
                raise end()
        repl(TTLEngine(lambda: 10), reader, out.append)
        self.assertTrue(all(p == 'mini-redis> ' for p in prompts))
        return out

    def test_basic(self):
        self.assertEqual(self.run_lines(['SET a x','GET a','EXISTS a','DBSIZE','KEYS','DEL a','GET a','exit']), ['OK','"x"','(integer) 1','(integer) 1','"a"','(integer) 1','(nil)'])
    def test_quoted(self):
        self.assertEqual(self.run_lines(['SET a "hello world"','GET a','quit']), ['OK','"hello world"'])
    def test_unknown(self):
        self.assertEqual(self.run_lines(['BOGUS','DBSIZE']), ["(error) ERR unknown command 'BOGUS'",'(integer) 0'])
    def test_arity(self):
        self.assertEqual(self.run_lines(['GET']), ["(error) ERR wrong number of arguments for 'GET' command"])
    def test_integer(self):
        self.assertEqual(self.run_lines(['EXPIRE a nope']), ['(error) ERR value is not an integer or out of range'])
    def test_oom(self):
        self.assertEqual(self.run_lines(['CONFIG SET maxmemory 1','SET a x','DBSIZE']), ['OK',"(error) OOM command not allowed when used_memory > 'maxmemory'",'(integer) 0'])
    def test_ttl_info(self):
        self.assertEqual(self.run_lines(['SET a x','EXPIRE a 3','TTL a','INFO memory']), ['OK','(integer) 1','(integer) 3','used_memory:2\nmaxmemory:0\nevicted_keys:0'])
    def test_empty_and_exit(self):
        self.assertEqual(self.run_lines([' ','QUIT','SET a x']), [])
    def test_ctrl_c(self):
        self.assertEqual(self.run_lines(['DBSIZE'], KeyboardInterrupt), ['(integer) 0'])
    def test_bad_quote(self):
        self.assertEqual(self.run_lines(['SET a "','DBSIZE']), ['(error) ERR invalid quoting','(integer) 0'])
PY
python3 -m unittest -v test_repl
sha256sum main.py test_repl.py
```

2026-12-12 격리 Python 3.13.5에서 10/10 PASS: 기본 6명령, 따옴표, 알 수 없는 명령, 인자 오류, 정수 오류, OOM, TTL/INFO, 빈 줄/종료, Ctrl+C, 잘못된 따옴표. 가상 시계로 만료 시간을 고정한다.
- main.py SHA-256: 2edc0539fc973d7cc3373c1414ee208f0cf028c82cc60b66c2bdffc216f7de9d
- test_repl.py SHA-256: a0cba0c53d5c5fa8aa9efc55c33a9de98eae291dd04113cb5b3955ff94c5a4d2

## 실습 9.4 — 직접 입력

```bash
python3 main.py
```

프롬프트에서 SET a "hello world", GET a, TTL a, INFO memory, BOGUS, GET, exit를 한 줄씩 입력한다. 기대: OK, "hello world", (integer) -1, used_memory:12 및 나머지 두 필드, 표준 오류 2개, 종료. TTL 3초 실습은 실제 시간 경과에 따라 값이 달라진다. 사용자 실제 출력은 직접 기록한다. 오류 시 모듈 위치와 실행 환경, 원문 출력 계약을 확인한다.

## 사용자 수행 기록

- [ ] 10개 시험 재현 및 실제 출력·환경·날짜·커밋 기록
- [ ] E01/E05 설명과 시연
- [ ] 사용자 숙달: NOT_VERIFIED (현행 제품 통합·최소 버전 CI PASS)
