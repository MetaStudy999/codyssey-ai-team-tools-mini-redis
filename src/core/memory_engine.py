# 메모리 엔진(MemoryEngine)은 기본 엔진의 저장 기능에 바이트 계산과
# 최근에 가장 오래 사용하지 않은 키를 제거하는 LRU 정책을 추가한다.
from .engine import Engine, CacheEntry


class MemoryEngine(Engine):
    """UTF-8 논리 메모리를 계산하고 가장 오래 사용하지 않은 키를 제거한다."""
    def __init__(self, *args, **kwargs):
        # super()로 부모 Engine의 초기화를 먼저 실행해 해시맵·리스트·힙을 준비한다.
        # used_memory는 논리 사용량, maxmemory는 최대 허용량(0이면 무제한),
        # evicted_keys는 메모리 한도 때문에 자동 제거한 누적 키 수이다.
        super().__init__(*args, **kwargs)
        self.used_memory = 0
        self.maxmemory = 0
        self.evicted_keys = 0

    @staticmethod
    def entry_bytes(key, value):
        """공식 산식: 키와 값의 UTF-8 인코딩 바이트 합계."""
        # 키와 값을 UTF-8로 변환한 바이트(Byte, B) 개수를 더한다.
        # 예: a와 123은 1+3=4바이트, 한과 글은 각각 3바이트로 합계 6바이트이다.
        # 이 미션은 노드·버킷·파이썬 객체의 실제 메모리 비용은 계산하지 않는다.
        # @staticmethod는 인스턴스 상태 없이 두 입력값만 사용한다는 뜻이다.
        return len(key.encode('utf-8')) + len(value.encode('utf-8'))

    def _delete(self, key):
        """공통 삭제를 호출하고 실제로 삭제한 값의 바이트 수만 차감한다."""
        entry = self.data.get(key)
        if entry is None:
            return 0
        # 삭제하기 전에 해당 항목의 크기를 기억한다. 삭제 후에는 값을 찾을 수 없기 때문이다.
        size = self.entry_bytes(key, entry.value)
        # 부모의 공통 삭제로 해시맵, LRU, TTL 상태를 정리하고 사용 바이트를 차감한다.
        # 만료·DEL·LRU 제거 모두 삭제 경로를 공유하므로 메모리 수치가 일관된다.
        removed = super()._delete(key)
        self.used_memory -= size
        return removed

    def _evict(self):
        """메모리 한도를 만족할 때까지 LRU 꼬리에서 제거한다."""
        # maxmemory가 0이면 무제한이어서 반복하지 않는다. 한도가 양수일 때만 초과 여부를 확인한다.
        # 예: 한도가 5B이고 사용량이 8B라면 한도 이하가 될 때까지 오래된 키를 제거한다.
        while self.maxmemory and self.used_memory > self.maxmemory:
            # LRU 꼬리(tail)에서 가장 오래 사용하지 않은 키를 바로 얻는다.
            key = self.lru.tail.data
            self._delete(key)
            # 메모리 부족으로 자동 제거(eviction)한 경우에만 누적 횟수를 1 증가시킨다.
            # 일반 DEL이나 TTL 만료 삭제는 이 횟수에 포함되지 않는다.
            self.evicted_keys += 1

    def _set(self, key, value):
        """만료 정리, 단일 항목 한도 확인, 저장, 자동 제거 순서로 진행한다."""
        # SET 전에 만료된 키를 제거해 이미 사용할 수 없는 데이터를 메모리 계산에서 제외한다.
        # 그 뒤 새 키/값이 차지할 바이트를 구한다.
        self._purge()
        size = self.entry_bytes(key, value)
        # 단일 항목이 한도보다 크면 기존 값/TTL을 바꾸기 전에 거부한다.
        # 한 항목 자체가 한도를 넘으면 메모리 부족(Out Of Memory, OOM) 오류를 반환한다.
        # 다른 키를 다 지워도 들어갈 수 없으므로 기존의 저장 값과 유효기간을 보존한다.
        if self.maxmemory and size > self.maxmemory:
            return "(error) OOM command not allowed when used_memory > 'maxmemory'"
        entry = self.data.get(key)
        # 새 키는 LRU 맨 앞에 넣고, 그 노드 참조 및 값을 해시맵에 함께 저장한다.
        if entry is None:
            self.data.put(key, CacheEntry(value, self.lru.insert_front(key)))
        else:
            # 덮어쓰기는 이전 크기를 차감하고 만료 시각을 초기화한다.
            # 덮어쓰기 예: a=123(4B)을 a=45(3B)로 바꾸면 기존 4B를 먼저 빼야 중복 계산하지 않는다.
            self.used_memory -= self.entry_bytes(key, entry.value)
            entry.value, entry.expires = value, None
            self.lru.move_to_front(entry.node)
        # 새 항목의 크기를 더한 다음 메모리 한도를 넘는지 확인하여 LRU 제거를 수행한다.
        self.used_memory += size
        self._evict()
        return 'OK'

    def _execute_args(self, args):
        """메모리 관련 명령을 처리하고 나머지는 기본 엔진에 전달한다."""
        cmd = args[0].upper()
        # 올바른 SET 명령은 메모리 계산을 포함하는 _set()으로 보낸다.
        if cmd == 'SET' and len(args) == 3:
            return self._set(args[1], args[2])
        # CONFIG SET maxmemory 5처럼 한도를 바이트로 설정한다.
        # 명령 이름·하위 명령·설정 이름·값까지 4개의 인자가 필요하다.
        if cmd == 'CONFIG' and len(args) == 4 and args[1].upper() == 'SET' and args[2].lower() == 'maxmemory':
            try:
                # ASCII 숫자(0~9)만으로 이루어졌는지 검사한다. 음수와 문자는 허용하지 않는다.
                if not args[3].isascii() or not args[3].isdecimal():
                    raise ValueError()
                limit = int(args[3])
            except ValueError:
                return '(error) ERR value is not an integer or out of range'
            self._purge()
            # 새 한도를 지정하고 즉시 검사한다. 기존 데이터가 새 한도보다 크면 LRU로 제거한다.
            self.maxmemory = limit
            self._evict()
            return 'OK'
        # INFO memory는 만료 정리 후 현재 사용량, 한도, 자동 제거 횟수를 보여 준다.
        if cmd == 'INFO' and len(args) == 2 and args[1].lower() == 'memory':
            self._purge()
            return f'used_memory:{self.used_memory}\nmaxmemory:{self.maxmemory}\nevicted_keys:{self.evicted_keys}'
        # CONFIG/INFO 형식이 맞지 않으면 오류, 다른 명령이면 부모 Engine에 처리하도록 넘긴다.
        if cmd in ('CONFIG', 'INFO'):
            return "(error) ERR wrong number of arguments for '" + cmd + "' command"
        return super()._execute_args(args)
