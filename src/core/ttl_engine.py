# 유효기간 엔진(TTLEngine)은 데이터의 수명(Time To Live, TTL)을 관리한다.
# 정규 표현식(Regular Expression, re)으로 EXPIRE의 초 입력 형식을 확인한다.
import re

from .engine import NANOSECONDS_PER_SECOND
from .memory_engine import MemoryEngine


class TTLEngine(MemoryEngine):
    """공통 삭제 및 메모리 규칙을 유지하며 유효기간 명령을 처리한다."""
    def _execute_args(self, args):
        """EXPIRE/TTL을 처리하고 다른 명령은 메모리 엔진에 전달한다."""
        # EXPIRE와 TTL만 이 계층의 담당이다. 다른 명령은 부모 MemoryEngine으로 보낸다.
        if args[0].upper() not in ('EXPIRE', 'TTL'):
            return super()._execute_args(args)
        cmd = args[0].upper()
        # EXPIRE a 3600은 3개 인자, TTL a는 2개 인자가 필요하다.
        if len(args) != (3 if cmd == 'EXPIRE' else 2):
            return "(error) ERR wrong number of arguments for '" + cmd + "' command"
        if cmd == 'EXPIRE':
            try:
                # fullmatch는 문자열 전체가 선택적 부호(+/-)와 숫자로만 구성되었는지 검사한다.
                # 예: 3600, -1은 허용하고 1.5, abc는 오류 처리한다.
                if not re.fullmatch(r'[+-]?[0-9]+', args[2]):
                    raise ValueError()
                seconds = int(args[2])
                # 정수로 바꾼 초는 부호 있는 64비트 정수 범위 안에서만 허용한다.
                if not -(2**63) <= seconds <= 2**63-1:
                    raise ValueError()
            except ValueError:
                return '(error) ERR value is not an integer or out of range'
        # 기존 만료를 먼저 정리하고 이번 명령에서 사용할 현재 기준 시각을 나노초로 받는다.
        now = self._purge()
        key = args[1]
        entry = self.data.get(key)
        # EXPIRE는 키가 이미 존재할 때만 만료 시간을 설정한다. 키가 없으면 0을 반환한다.
        if cmd == 'EXPIRE':
            if entry is None:
                return '(integer) 0'
            # 0초 이하라면 예약하지 않고 즉시 삭제한다. 삭제할 때 메모리와 LRU 정보도 정리한다.
            if seconds <= 0:
                self._delete(key)
            else:
                # 만료 시각 = 현재 나노초 + 입력 초 × 1,000,000,000.
                # 예: EXPIRE a 3600은 3600초, 즉 1시간 후 만료이며 밀리초가 아니다.
                # 새 시각과 키를 최소 힙에 넣어 가장 빠른 만료부터 확인할 수 있게 한다.
                # 기존 예약은 지연 삭제 방식으로 남고 만료 정리 시 현재 항목의 만료 시각과 비교한다.
                entry.expires = now + seconds * NANOSECONDS_PER_SECOND
                self.heap.push((entry.expires, key))
            return '(integer) 1'
        # -2: 존재하지 않는 키, -1: 존재하지만 유효기간이 없는 키.
        if entry is None:
            return '(integer) -2'
        if entry.expires is None:
            return '(integer) -1'
        # 정수 나노초로 올림 계산하여 매우 큰 TTL도 정밀도를 보존한다.
        # TTL은 만료 시각에서 현재 시각을 빼서 남은 나노초를 얻는다.
        remaining = entry.expires - now
        # 예: 1.2초가 남으면 2를 반환한다. 나눗셈 전에 1초-1ns를 더하고 정수 몫을 구해 올림한다.
        # 부동소수점 변환 없이 계산하므로 큰 정수 만료 시간에서도 정밀도를 유지할 수 있다.
        seconds = (remaining + NANOSECONDS_PER_SECOND - 1) // NANOSECONDS_PER_SECOND
        return f'(integer) {seconds}'
