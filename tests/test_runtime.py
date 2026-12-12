import subprocess
import sys
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ttl_engine import TTLEngine


CLI = (sys.executable, '-B', '-u', '-X', 'utf8', str(Path(__file__).resolve().parents[1] / 'main.py'))
PROMPT = 'mini-redis> '
TIMEOUT = 10


class RuntimeTests(unittest.TestCase):
    def test_cli_all_commands_share_state(self):
        steps = (
            ('CONFIG SET maxmemory 10', 'OK'),
            ('SET a "한 글"', 'OK'),
            ('SET b x', 'OK'),
            ('EXPIRE b 3600', '(integer) 1'),
            ('GET a', '"한 글"'),
            ('SET c y', 'OK'),
            ('TTL b', '(integer) -2'),
            ('EXISTS b', '(integer) 0'),
            ('DBSIZE', '(integer) 2'),
            ('INFO memory', 'used_memory:10\nmaxmemory:10\nevicted_keys:1'),
            ('DEL a', '(integer) 1'),
            ('KEYS', '"c"'),
            ('EXPIRE c 3600', '(integer) 1'),
            ('SET c z', 'OK'),
            ('TTL c', '(integer) -1'),
            ('INFO memory', 'used_memory:2\nmaxmemory:10\nevicted_keys:1'),
        )
        commands = ''.join(f'{command}\n' for command, _ in steps) + 'quit\n'
        expected = ''.join(f'{PROMPT}{output}\n' for _, output in steps) + PROMPT

        result = subprocess.run(
            CLI, input=commands, capture_output=True, text=True, encoding='utf-8', timeout=TIMEOUT
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertEqual(result.stdout, expected)

    def test_cli_prompt_and_termination(self):
        for terminator in ('exit', 'quit', ''):
            with self.subTest(terminator=terminator or 'EOF'):
                commands = 'DBSIZE\n'
                if terminator:
                    commands += f'{terminator}\nSET ignored value\n'
                result = subprocess.run(
                    CLI, input=commands, capture_output=True, text=True, timeout=TIMEOUT
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, '')
                self.assertEqual(result.stdout, f'{PROMPT}(integer) 0\n{PROMPT}')

    def test_cli_real_time_expiry(self):
        with subprocess.Popen(
            CLI, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True
        ) as process, ThreadPoolExecutor(max_workers=1) as reader:
            try:
                process.stdin.write('SET a x\nEXPIRE a 1\n')
                process.stdin.flush()
                responses = reader.submit(
                    lambda: ''.join(process.stdout.readline() for _ in range(2))
                )
                self.assertEqual(
                    responses.result(timeout=TIMEOUT), f'{PROMPT}OK\n{PROMPT}(integer) 1\n'
                )

                # The child acknowledged EXPIRE before the real-time wait begins.
                time.sleep(1.05)
                process.stdin.write('GET a\nTTL a\nINFO memory\nSET b y\nGET b\nquit\n')
                process.stdin.close()
                self.assertEqual(process.wait(timeout=TIMEOUT), 0)
                self.assertEqual(
                    process.stdout.read(),
                    f'{PROMPT}(nil)\n{PROMPT}(integer) -2\n'
                    f'{PROMPT}used_memory:0\nmaxmemory:0\nevicted_keys:0\n'
                    f'{PROMPT}OK\n{PROMPT}"y"\n{PROMPT}',
                )
            finally:
                if process.poll() is None:
                    process.kill()
                    process.wait(timeout=TIMEOUT)

    def test_ttl_preserves_maximum_expiry_seconds(self):
        now = 10.0
        engine = TTLEngine(lambda: now)
        max_seconds = 2**63 - 1
        self.assertEqual(engine.execute('SET a x'), 'OK')
        self.assertEqual(engine.execute(f'EXPIRE a {max_seconds}'), '(integer) 1')
        self.assertEqual(engine.execute('TTL a'), f'(integer) {max_seconds}')
        now += 1.0
        self.assertEqual(engine.execute('TTL a'), f'(integer) {max_seconds - 1}')
