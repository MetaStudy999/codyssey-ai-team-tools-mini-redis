# 기본 엔진(Engine)은 문자열 명령을 해석하고 세 자료구조를 함께 관리한다.
# json은 문자열 출력 형식, shlex는 따옴표를 포함한 명령 분리, time은 시간 측정에 사용한다.
import json
import shlex
import time
from ..structures.hash_map import HashMap
from ..structures.linked_list import DoublyLinkedList
from ..structures.min_heap import MinHeap


# 1초는 1,000,000,000 나노초(ns)이다.
# 사용자 입력은 초 단위이지만 내부 만료 시각은 정수 나노초로 계산한다.
NANOSECONDS_PER_SECOND = 1_000_000_000


# 해시맵의 값에 넣는 저장 항목(Cache Entry)이다.
# HashEntry는 해시 충돌 연결을 담당하지만 CacheEntry는 실제 값과 관리 정보를 담는다.
class CacheEntry:
    """저장 값, 최근 사용 순서(LRU) 노드, 만료 시각(나노초)을 함께 보관한다."""

    def __init__(self, value, node):
        # value는 실제 저장 문자열, node는 LRU 연결 리스트에서 이 키가 있는 위치이다.
        # expires는 만료 시각으로 None이면 유효기간 제한이 없다.
        self.value = value
        self.node = node
        self.expires = None


# 기존 교안의 Entry 이름을 계속 사용할 수 있도록 별칭을 유지한다.
Entry = CacheEntry


class Engine:
    """해시맵·LRU 리스트·만료 힙을 연결하여 기본 명령을 처리한다."""

    def __init__(self, clock=None):
        """시계 함수를 주입하면 실습에서 기다리지 않고 만료를 재현할 수 있다."""
        # data: 키 → CacheEntry를 찾아 값/노드/만료 시각을 얻는 해시맵(Hash Map).
        # lru: 가장 오래 사용하지 않은 항목(Least Recently Used, LRU)을 찾기 위한 이중 연결 리스트.
        # heap: 유효기간(Time To Live, TTL)이 먼저 끝나는 예약을 찾는 최소 힙(Min Heap).
        # 세 자료구조는 각자의 역할을 수행하고 같은 키를 기준으로 연결된다.
        self.data = HashMap()
        self.lru = DoublyLinkedList()
        self.heap = MinHeap()
        self._clock = clock

    def _now_ns(self):
        """단조 시계를 정수 나노초로 반환한다. 실습 시 주입한 시계를 이용한다."""
        # 단조 시계(monotonic clock)는 시스템 날짜 변경과 무관하게 경과 시간을 재는 시계이다.
        # 테스트용 clock이 주어지면 초 단위 값을 내부 나노초 단위로 변환한다.
        if self._clock is None:
            return time.monotonic_ns()
        return int(self._clock() * NANOSECONDS_PER_SECOND)

    def _delete(self, key):
        """값·LRU 노드를 제거하고 만료 기록을 무효화한다."""
        # 삭제할 키의 저장 항목을 먼저 찾는다. 없으면 0, 실제로 삭제하면 1을 반환한다.
        entry = self.data.get(key)
        if entry is None:
            return 0
        # 현재 만료 예약을 무효화하고 저장 항목이 보관한 노드 참조로 LRU에서 바로 지운다.
        # 힙의 옛 예약은 즉시 검색해 삭제하지 않고 만료 정리에서 걸러 낸다.
        entry.expires = None
        self.lru.remove_node(entry.node)
        # 마지막으로 해시맵에서 키를 제거한다. MemoryEngine에서는 사용 바이트도 함께 차감한다.
        self.data.remove(key)
        return 1

    def _purge(self):
        """만료 키를 정리하고 이번 명령의 기준 시각을 반환한다."""
        # 명령 실행 전에 만료 정리(purge)를 수행한다. 기준 시각은 한 번만 읽는다.
        # 힙이 비어 있지 않고 루트의 만료 시각(튜플의 0번 값)이 현재 시각 이하면 반복한다.
        # 가장 빠른 예약이 아직 만료되지 않았다면 다른 예약도 아직 만료되지 않았다.
        now = self._now_ns()
        while self.heap.size() and self.heap.peek()[0] <= now:
            # 만료 시각과 키를 꺼낸 후 해시맵의 현재 항목을 조회한다.
            expires, key = self.heap.pop()
            entry = self.data.get(key)
            # 덮어쓰기·삭제·재설정으로 무효화된 힙 기록은 현재 엔트리와 비교하여 건너뛴다.
            # 예: EXPIRE a 5 이후 SET a 새값으로 덮어쓰면 현재 expires는 None이다.
            # 옛 5초 예약이 힙에서 나오더라도 값이 일치하지 않으므로 새 값을 삭제하지 않는다.
            # 이렇게 오래된 예약을 나중에 처리하는 방법을 지연 삭제(Lazy Deletion)라고 한다.
            if entry is not None and entry.expires == expires:
                self._delete(key)
        return now

    def schedule_for_test(self, key, expires):
        """메모리 실습에서 초 단위 절대 만료 시각을 지정한다."""
        self._purge()
        entry = self.data.get(key)
        if entry is None:
            return False
        # 테스트용 절대 만료 시각(초)을 나노초로 바꿔 저장하고 힙에 새 예약을 추가한다.
        # 실제 사용자 EXPIRE 명령은 ttl_engine.py에서 현재 시각에 초를 더한다.
        entry.expires = int(expires * NANOSECONDS_PER_SECOND)
        self.heap.push((entry.expires, key))
        return True

    def execute(self, line):
        """입력 문자열을 한 번 분석한 뒤 유효한 명령을 처리 계층으로 보낸다."""
        try:
            # 명령 문자열을 인자 목록으로 나눈다(명령 해석, Parsing).
            # 예: SET name "Hello World" → ["SET", "name", "Hello World"]
            # 공백이 포함된 따옴표 값도 한 개의 인자로 유지한다.
            args = shlex.split(line)
        # 따옴표가 닫히지 않은 입력 등 해석할 수 없는 문자열이면 오류를 반환한다.
        except ValueError:
            return '(error) ERR invalid quoting'
        if not args:
            return '(error) ERR empty command'
        # 문자열을 다시 분리하지 않고 목록을 넘긴다. 실제 CLI의 TTLEngine부터
        # 각 계층의 _execute_args()가 자신이 담당하지 않는 명령을 부모에 전달한다.
        return self._execute_args(args)

    def _execute_args(self, args):
        """이미 분석된 인자로 기본 명령을 처리한다."""
        # 첫 인자는 명령어이다. upper()로 대문자화해 set과 SET을 동일하게 처리한다.
        cmd = args[0].upper()
        # 각 명령에 필요한 인자 개수이다(명령어 자체도 포함).
        # 예: SET a 123은 3개, GET a는 2개, KEYS는 1개여야 한다.
        counts = (('SET', 3), ('GET', 2), ('DEL', 2), ('EXISTS', 2), ('DBSIZE', 1), ('KEYS', 1))
        count = None
        for name, n in counts:
            if name == cmd:
                count = n
                break
        # 알 수 없는 명령인지, 필요한 인자 수와 실제 인자 수가 다른지 먼저 검사한다.
        if count is None:
            return "(error) ERR unknown command '" + cmd + "'"
        if len(args) != count:
            return "(error) ERR wrong number of arguments for '" + cmd + "' command"
        # 정상 형식의 명령만 만료를 정리한 후 실제 데이터에 접근한다.
        self._purge()
        # 개수와 목록 명령은 만료 정리 후 개별 키 없이 처리한다.
        # DBSIZE는 만료 정리 후 남은 키 개수만 출력한다.
        if cmd == 'DBSIZE':
            return f'(integer) {self.data.size()}'
        # KEYS는 해시맵의 모든 키를 출력한다. 순서는 정렬되지 않는다.
        # json.dumps는 문자열에 따옴표를 붙이고 ensure_ascii=False는 한글을 그대로 표시한다.
        if cmd == 'KEYS':
            keys = self.data.keys()
            return '\n'.join(json.dumps(k, ensure_ascii=False) for k in keys) if keys else '(empty array)'
        # 두 번째 인자는 키이다. 해시맵에서 해당 키의 저장 항목을 찾는다.
        key = args[1]
        entry = self.data.get(key)
        # SET a 123: a가 없으면 새 저장 항목과 LRU 노드를 만든다.
        # 이미 있으면 값만 교체하고 만료를 초기화하며 기존 노드를 머리로 옮긴다.
        # 실제 CLI의 SET은 MemoryEngine._set()이 메모리 계산까지 포함해 처리한다.
        if cmd == 'SET':
            if entry is None:
                self.data.put(key, CacheEntry(args[2], self.lru.insert_front(key)))
            else:
                entry.value, entry.expires = args[2], None
                self.lru.move_to_front(entry.node)
            return 'OK'
        # 살아 있는 키를 조회했을 때만 최근 사용 순서를 갱신한다.
        # GET a: 만료 정리 → 해시맵 조회 → 없으면 (nil), 있으면 기존 노드를 머리로 이동
        # → 값의 문자열 형식을 반환한다. 해시맵의 노드 참조로 리스트 재검색을 피한다.
        if cmd == 'GET':
            if entry is None:
                return '(nil)'
            self.lru.move_to_front(entry.node)
            return json.dumps(entry.value, ensure_ascii=False)
        # DEL은 공통 삭제 메서드를 이용해 세 자료구조의 상태를 맞춘다.
        if cmd == 'DEL':
            return f'(integer) {self._delete(key)}'
        # 남은 명령은 EXISTS이다. 키가 있으면 True를 1로, 없으면 False를 0으로 변환한다.
        # EXISTS는 값을 읽거나 쓰지 않으므로 LRU 사용 순서는 바꾸지 않는다.
        return f'(integer) {int(entry is not None)}'
