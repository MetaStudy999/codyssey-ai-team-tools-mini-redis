"""Measure bucket occupancy, peak RSS, and a simultaneous TTL purge on Linux."""
import resource
import sys
from time import perf_counter

from src.core.ttl_engine import TTLEngine


def main(count):
    now = 0
    engine = TTLEngine(lambda: now)
    start = perf_counter()
    for index in range(count):
        response = engine.execute(f'SET k{index} x')
        assert response == 'OK'
    set_elapsed = perf_counter() - start
    assert engine.data.size() == count
    peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

    start = perf_counter()
    for index in range(count):
        assert engine.execute(f'GET k{index}') == '"x"'
    get_elapsed = perf_counter() - start
    print(f"count={count} set_s={set_elapsed:.6f} get_s={get_elapsed:.6f}")

    occupied = longest = 0
    for node in engine.data.buckets:
        length = 0
        while node is not None:
            length += 1
            node = node.next
        occupied += int(length > 0)
        longest = max(longest, length)
    print(
        f'keys={count} buckets={len(engine.data.buckets)} occupied={occupied} '
        f'entries_after_chain_heads={count - occupied} max_chain={longest} '
        f'logical_bytes={engine.used_memory} peak_rss_kib={peak_rss}'
    )

    for index in range(count):
        response = engine.execute(f'EXPIRE k{index} 1')
        assert response == '(integer) 1'
    assert engine.heap.size() == count
    now = 1
    start = perf_counter()
    remaining = engine.execute('DBSIZE')
    elapsed = perf_counter() - start
    assert remaining == '(integer) 0'
    assert engine.heap.size() == engine.used_memory == engine.evicted_keys == 0
    print(f'due={count} purge_s={elapsed:.6f} remaining=0 used_memory=0 evicted_keys=0')


if __name__ == '__main__':
    main(int(sys.argv[1]))
