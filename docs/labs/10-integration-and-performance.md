# B5-1 제10장 실습. 통합 실습과 기능·성능 검증

> 실습 V1.1 · 초판 통합 예제 6/6 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/10-integration-and-performance.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 10.1 — 독립 환경 및 앞 장 코드

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.8 이상 필요. 실패 시 중단한다. 새 폴더에 제9장의 동일한 일곱 모듈을 준비한다.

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

## 실습 10.2 — 10종 명령 통합 및 자료형 검사

```bash
cat > test_integration.py <<'PY'
import ast
import unittest
from pathlib import Path
from ttl_engine import TTLEngine


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.now = 100
        self.e = TTLEngine(lambda: self.now)
        self.c = self.e.execute

    def test_all_commands(self):
        for line, expected in (
            ('SET a x','OK'), ('GET a','"x"'), ('EXISTS a','(integer) 1'),
            ('DBSIZE','(integer) 1'), ('KEYS','"a"'), ('EXPIRE a 2','(integer) 1'),
            ('TTL a','(integer) 2'), ('CONFIG SET maxmemory 2','OK'),
            ('INFO memory','used_memory:2\nmaxmemory:2\nevicted_keys:0'),
            ('DEL a','(integer) 1')):
            self.assertEqual(self.c(line), expected)

    def test_lru_utf8(self):
        self.c('CONFIG SET maxmemory 8'); self.c('SET 한 값'); self.c('SET a x')
        self.c('GET 한'); self.c('SET b y')
        self.assertEqual(self.c('GET a'), '(nil)')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (8, 1))

    def test_expiry_before_eviction(self):
        self.c('CONFIG SET maxmemory 4'); self.c('SET a x'); self.c('EXPIRE a 1')
        self.c('SET b y'); self.now += 1; self.c('SET c z')
        self.assertEqual(self.c('TTL a'), '(integer) -2')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (4, 0))

    def test_oom_preserves_ttl(self):
        self.c('CONFIG SET maxmemory 2'); self.c('SET a x'); self.c('EXPIRE a 3')
        self.assertTrue(self.c('SET a long').startswith('(error) OOM'))
        self.assertEqual(self.c('TTL a'), '(integer) 3')
        self.assertEqual(self.c('GET a'), '"x"')

    def test_errors_and_state(self):
        for line in ('BAD','GET','EXPIRE a nope','CONFIG SET maxmemory -1'):
            self.assertTrue(self.c(line).startswith('(error)'))
        self.assertEqual(self.c('DBSIZE'), '(integer) 0')

    def test_source_restrictions(self):
        for name in ('linked_list','hash_map','min_heap','engine','memory_engine','ttl_engine','main'):
            tree = ast.parse(Path(name+'.py').read_text())
            for node in ast.walk(tree):
                self.assertFalse(isinstance(node, (ast.Dict, ast.Set, ast.DictComp, ast.SetComp)))
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    self.assertNotIn(node.func.id, ('dict','set'))
                if isinstance(node, ast.Import):
                    self.assertFalse(any(a.name.split('.')[0] in ('collections','heapq') for a in node.names))
                if isinstance(node, ast.ImportFrom):
                    self.assertNotIn((node.module or '').split('.')[0], ('collections','heapq'))
PY
python3 -m unittest -v test_integration
```

가상 시계로 TTL 경계를 정확히 제어한다. AST는 자료형 리터럴·호출·직접 import를 검사한다. 실제 시험 6/6 PASS: 전체 명령 10종, LRU와 한글 메모리, 만료 우선, OOM의 TTL 보존, 오류 후 상태, 제한 자료형 정적 검사. 금지 자료형 검사는 직접 작성한 일곱 제품 파일 범위이며 간접 사용을 모두 검출한다고 주장하지 않는다.

## 실습 10.3 — 입력 크기별 벤치마크

```bash
cat > benchmark.py <<'PY'
from time import perf_counter
from statistics import median
from ttl_engine import TTLEngine

for n in (100, 1000, 10000):
    e = TTLEngine()
    for i in range(n):
        assert e.execute(f'SET k{i} x') == 'OK'
    samples = []
    for _ in range(3):
        start = perf_counter()
        for i in range(n):
            assert e.execute(f'GET k{i}') == '"x"'
        samples.append((perf_counter()-start)*1000000/n)
    print(f'n={n} median_us_per_GET={median(samples):.3f} used_memory={e.used_memory}')
PY
python3 benchmark.py
sha256sum test_integration.py benchmark.py
```

perf_counter는 경과 시간, median은 세 번의 1회 평균 소요 시간 중 중앙값이다. 실제 시험은 100/1000/10000개만 실행했다. 2026-12-12 격리 Python 3.13.5의 실제 출력:

```text
n=100 median_us_per_GET=15.706 used_memory=390
n=1000 median_us_per_GET=14.403 used_memory=4890
n=10000 median_us_per_GET=15.672 used_memory=58890
```

동일 명령을 다시 실행하면 시간은 달라질 수 있다. 출력은 공식 논리적 바이트이지 프로세스 RSS가 아니다. 10만 건·실제 메모리 오버헤드는 미측정.
- test_integration.py SHA-256: 7c57cb786b7c87735361932b2ee74b07004ccbdd00bc6f92a249f1b1ef32d592
- benchmark.py SHA-256: 6499b15c8db9196bf07032d5a7bbdfb164327c37724415bb4db4690a15e1a75b

## 실습 10.4 — 재현 및 평가

python3 main.py에서 SET/GET/DEL/EXISTS/DBSIZE/KEYS, CONFIG SET maxmemory/INFO memory, EXPIRE/TTL을 직접 재현한다. 공식 예제 30바이트 및 한글 바이트 계산도 재현한다. 입력 오류를 넣고 다음 명령이 가능한지 확인한다. 성능 측정 결과와 실제 환경·Python 버전·Git 커밋·출력을 기록한다. Python 3.8 실제 호환 시험과 사용자 직접 인수는 NOT_VERIFIED.

현행 저장소 루트의 10만 건 병목 실험은 `python3 -B -m benchmarks.repeat_measurements --repeats 3 --sizes 100000`으로 재현한다. [제10장 교안](../chapters/10-integration-and-performance.md)에 실측과 샤딩·병렬화·I/O 제약 및 개선 제안을 구분했다. 이 명령은 샤딩이나 병렬 처리의 성능을 측정하는 것이 아니다.

## 사용자 수행 기록

- [ ] 통합 시험 6건 및 명령 10종 재현
- [ ] AST 검사와 수동 주석·모듈 검토
- [ ] 벤치마크 실제 수치 및 한계 설명
- [ ] E01/E02/E04/E05/E16/E17 설명 및 증거
- [ ] 사용자 숙달 및 최종 인수: NOT_VERIFIED
