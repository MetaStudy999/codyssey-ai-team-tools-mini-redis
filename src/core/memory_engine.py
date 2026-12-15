from .engine import Engine, CacheEntry


class MemoryEngine(Engine):
    """UTF-8 논리 메모리를 계산하고 가장 오래 사용하지 않은 키를 제거한다."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.used_memory = 0
        self.maxmemory = 0
        self.evicted_keys = 0

    @staticmethod
    def entry_bytes(key, value):
        """공식 산식: 키와 값의 UTF-8 인코딩 바이트 합계."""
        return len(key.encode('utf-8')) + len(value.encode('utf-8'))

    def _delete(self, key):
        """공통 삭제를 호출하고 실제로 삭제한 값의 바이트 수만 차감한다."""
        entry = self.data.get(key)
        if entry is None:
            return 0
        size = self.entry_bytes(key, entry.value)
        removed = super()._delete(key)
        self.used_memory -= size
        return removed

    def _evict(self):
        """메모리 한도를 만족할 때까지 LRU 꼬리에서 제거한다."""
        while self.maxmemory and self.used_memory > self.maxmemory:
            key = self.lru.tail.data
            self._delete(key)
            self.evicted_keys += 1

    def _set(self, key, value):
        """만료 정리, 단일 항목 한도 확인, 저장, 자동 제거 순서로 진행한다."""
        self._purge()
        size = self.entry_bytes(key, value)
        # 단일 항목이 한도보다 크면 기존 값/TTL을 바꾸기 전에 거부한다.
        if self.maxmemory and size > self.maxmemory:
            return "(error) OOM command not allowed when used_memory > 'maxmemory'"
        entry = self.data.get(key)
        if entry is None:
            self.data.put(key, CacheEntry(value, self.lru.insert_front(key)))
        else:
            # 덮어쓰기는 이전 크기를 차감하고 만료 시각을 초기화한다.
            self.used_memory -= self.entry_bytes(key, entry.value)
            entry.value, entry.expires = value, None
            self.lru.move_to_front(entry.node)
        self.used_memory += size
        self._evict()
        return 'OK'

    def _execute_args(self, args):
        """메모리 관련 명령을 처리하고 나머지는 기본 엔진에 전달한다."""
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
        return super()._execute_args(args)
