import re

from .engine import NANOSECONDS_PER_SECOND
from .memory_engine import MemoryEngine


class TTLEngine(MemoryEngine):
    """공통 삭제 및 메모리 규칙을 유지하며 유효기간 명령을 처리한다."""
    def _execute_args(self, args):
        """EXPIRE/TTL을 처리하고 다른 명령은 메모리 엔진에 전달한다."""
        if args[0].upper() not in ('EXPIRE', 'TTL'):
            return super()._execute_args(args)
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
        now = self._purge()
        key = args[1]
        entry = self.data.get(key)
        if cmd == 'EXPIRE':
            if entry is None:
                return '(integer) 0'
            if seconds <= 0:
                self._delete(key)
            else:
                entry.expires = now + seconds * NANOSECONDS_PER_SECOND
                self.heap.push((entry.expires, key))
            return '(integer) 1'
        # -2: 존재하지 않는 키, -1: 존재하지만 유효기간이 없는 키.
        if entry is None:
            return '(integer) -2'
        if entry.expires is None:
            return '(integer) -1'
        # 정수 나노초로 올림 계산하여 매우 큰 TTL도 정밀도를 보존한다.
        remaining = entry.expires - now
        seconds = (remaining + NANOSECONDS_PER_SECOND - 1) // NANOSECONDS_PER_SECOND
        return f'(integer) {seconds}'
