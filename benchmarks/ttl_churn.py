"""반복 EXPIRE가 최소 힙의 실제 원소 수/할당 용량에 미치는 영향을 확인한다."""
import json
import sys

from src.core.ttl_engine import TTLEngine


def main(repeats):
    if repeats < 1:
        raise ValueError('repeats must be positive')
    now = 0
    engine = TTLEngine(lambda: now)

    def snapshot(label):
        return {'step': label, 'keys': engine.data.size(), 'heap_records': engine.heap.size(),
                'heap_slots': len(engine.heap._items), 'logical_bytes': engine.used_memory,
                'evicted_keys': engine.evicted_keys}

    assert engine.execute('SET key value') == 'OK'
    points = [snapshot('after_set')]
    for seconds in range(1, repeats + 1):
        assert engine.execute(f'EXPIRE key {seconds}') == '(integer) 1'
    points.append(snapshot('after_reschedule'))
    now = repeats - 1
    assert engine.execute('GET key') == '"value"'
    points.append(snapshot('after_old_deadlines'))
    now = repeats
    assert engine.execute('GET key') == '(nil)'
    points.append(snapshot('after_final_expiry'))
    assert engine.data.size() == engine.heap.size() == engine.used_memory == engine.evicted_keys == 0
    print(json.dumps({'reschedules': repeats, 'observations': points}, indent=2))


if __name__ == '__main__':
    main(int(sys.argv[1]))
