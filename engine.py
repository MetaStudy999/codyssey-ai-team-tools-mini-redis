import json
import shlex
import time
from hash_map import HashMap
from linked_list import DoublyLinkedList
from min_heap import MinHeap


NANOSECONDS_PER_SECOND = 1_000_000_000


class Entry:
    """Stored value, LRU node, and optional monotonic deadline in nanoseconds."""

    def __init__(self, value, node):
        self.value = value
        self.node = node
        self.expires = None


class Engine:
    """String commands backed by a map, an LRU list, and an expiration heap."""

    def __init__(self, clock=None):
        """An injected clock returns seconds so lab fixtures can use fake time."""
        self.data = HashMap()
        self.lru = DoublyLinkedList()
        self.heap = MinHeap()
        self._clock = clock

    def _now_ns(self):
        if self._clock is None:
            return time.monotonic_ns()
        return int(self._clock() * NANOSECONDS_PER_SECOND)

    def _delete(self, key):
        entry = self.data.get(key)
        if entry is None:
            return 0
        entry.expires = None
        self.lru.remove_node(entry.node)
        self.data.remove(key)
        return 1

    def _purge(self):
        """Remove expired keys and return the command's time snapshot."""
        now = self._now_ns()
        while self.heap.size() and self.heap.peek()[0] <= now:
            expires, key = self.heap.pop()
            entry = self.data.get(key)
            # Overwrites, deletes, and reschedules invalidate old heap records.
            if entry is not None and entry.expires == expires:
                self._delete(key)
        return now

    def schedule_for_test(self, key, expires):
        """Schedule an absolute time in seconds for the memory lab fixture."""
        self._purge()
        entry = self.data.get(key)
        if entry is None:
            return False
        entry.expires = int(expires * NANOSECONDS_PER_SECOND)
        self.heap.push((entry.expires, key))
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
