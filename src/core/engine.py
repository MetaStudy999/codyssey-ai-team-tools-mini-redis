import json
import shlex
import time
from ..structures.hash_map import HashMap
from ..structures.linked_list import DoublyLinkedList
from ..structures.min_heap import MinHeap


NANOSECONDS_PER_SECOND = 1_000_000_000


class CacheEntry:
    """저장 값, 최근 사용 순서(LRU) 노드, 만료 시각(나노초)을 함께 보관한다."""

    def __init__(self, value, node):
        self.value = value
        self.node = node
        self.expires = None


# 기존 교안의 Entry 이름을 계속 사용할 수 있도록 별칭을 유지한다.
Entry = CacheEntry


class Engine:
    """해시맵·LRU 리스트·만료 힙을 연결하여 기본 명령을 처리한다."""

    def __init__(self, clock=None):
        """시계 함수를 주입하면 실습에서 기다리지 않고 만료를 재현할 수 있다."""
        self.data = HashMap()
        self.lru = DoublyLinkedList()
        self.heap = MinHeap()
        self._clock = clock

    def _now_ns(self):
        """단조 시계를 정수 나노초로 반환한다. 실습 시 주입한 시계를 이용한다."""
        if self._clock is None:
            return time.monotonic_ns()
        return int(self._clock() * NANOSECONDS_PER_SECOND)

    def _delete(self, key):
        """값·LRU 노드를 제거하고 만료 기록을 무효화한다."""
        entry = self.data.get(key)
        if entry is None:
            return 0
        entry.expires = None
        self.lru.remove_node(entry.node)
        self.data.remove(key)
        return 1

    def _purge(self):
        """만료 키를 정리하고 이번 명령의 기준 시각을 반환한다."""
        now = self._now_ns()
        while self.heap.size() and self.heap.peek()[0] <= now:
            expires, key = self.heap.pop()
            entry = self.data.get(key)
            # 덮어쓰기·삭제·재설정으로 무효화된 힙 기록은 현재 엔트리와 비교하여 건너뛴다.
            if entry is not None and entry.expires == expires:
                self._delete(key)
        return now

    def schedule_for_test(self, key, expires):
        """메모리 실습에서 초 단위 절대 만료 시각을 지정한다."""
        self._purge()
        entry = self.data.get(key)
        if entry is None:
            return False
        entry.expires = int(expires * NANOSECONDS_PER_SECOND)
        self.heap.push((entry.expires, key))
        return True

    def execute(self, line):
        """입력 문자열을 한 번 분석한 뒤 유효한 명령을 처리 계층으로 보낸다."""
        try:
            args = shlex.split(line)
        except ValueError:
            return '(error) ERR invalid quoting'
        if not args:
            return '(error) ERR empty command'
        return self._execute_args(args)

    def _execute_args(self, args):
        """이미 분석된 인자로 기본 명령을 처리한다."""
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
        # 개수와 목록 명령은 만료 정리 후 개별 키 없이 처리한다.
        if cmd == 'DBSIZE':
            return f'(integer) {self.data.size()}'
        if cmd == 'KEYS':
            keys = self.data.keys()
            return '\n'.join(json.dumps(k, ensure_ascii=False) for k in keys) if keys else '(empty array)'
        key = args[1]
        entry = self.data.get(key)
        if cmd == 'SET':
            if entry is None:
                self.data.put(key, CacheEntry(args[2], self.lru.insert_front(key)))
            else:
                entry.value, entry.expires = args[2], None
                self.lru.move_to_front(entry.node)
            return 'OK'
        # 살아 있는 키를 조회했을 때만 최근 사용 순서를 갱신한다.
        if cmd == 'GET':
            if entry is None:
                return '(nil)'
            self.lru.move_to_front(entry.node)
            return json.dumps(entry.value, ensure_ascii=False)
        if cmd == 'DEL':
            return f'(integer) {self._delete(key)}'
        return f'(integer) {int(entry is not None)}'
