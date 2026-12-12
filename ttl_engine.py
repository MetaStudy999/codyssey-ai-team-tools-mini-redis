import re
import shlex

from engine import NANOSECONDS_PER_SECOND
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
        if entry is None:
            return '(integer) -2'
        if entry.expires is None:
            return '(integer) -1'
        remaining = entry.expires - now
        seconds = (remaining + NANOSECONDS_PER_SECOND - 1) // NANOSECONDS_PER_SECOND
        return f'(integer) {seconds}'
