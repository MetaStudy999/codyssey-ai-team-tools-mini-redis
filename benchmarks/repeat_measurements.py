"""각 입력 규모를 독립 프로세스에서 반복 실행하고 원본/평균/범위를 출력한다."""
import argparse
import json
import platform
import re
from statistics import mean
import subprocess
import sys


def run(size):
    result = subprocess.run([sys.executable, '-B', '-m', 'benchmarks.measure_engine', str(size)],
                            capture_output=True, text=True, check=True)
    output = result.stdout.strip()
    fields = dict(re.findall(r'(\w+)=([0-9.]+)', output))
    assert int(fields['keys']) == int(fields['due']) == size
    assert all(int(fields[key]) == 0 for key in ('remaining', 'used_memory', 'evicted_keys'))
    return {'stdout': output, **{k: float(fields[k]) for k in ('set_s', 'get_s', 'purge_s')},
            **{k: int(fields[k]) for k in ('peak_rss_kib', 'logical_bytes', 'max_chain')}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repeats', type=int, default=3)
    parser.add_argument('--sizes', nargs='+', type=int, default=[0, 1000, 10000, 100000])
    args = parser.parse_args()
    if args.repeats < 1 or any(n < 0 for n in args.sizes):
        parser.error('repeats must be positive and sizes non-negative')
    groups = []
    for size in args.sizes:
        samples = [run(size) for _ in range(args.repeats)]
        stats = {}
        for key in ('set_s', 'get_s', 'purge_s', 'peak_rss_kib'):
            values = [sample[key] for sample in samples]
            stats[key] = {'mean': round(mean(values), 6), 'min': min(values), 'max': max(values)}
        groups.append({'count': size, 'samples': samples, 'summary': stats})
    print(json.dumps({'python': sys.version.split()[0], 'platform': platform.system() + ' ' + platform.machine(),
                      'repeats': args.repeats, 'groups': groups}, indent=2))


if __name__ == '__main__':
    main()
