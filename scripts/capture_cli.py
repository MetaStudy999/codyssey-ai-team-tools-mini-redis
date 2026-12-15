"""Linux PTY에서 실제 CLI 입력과 응답을 기다리며 터미널 기록을 수집한다."""
import argparse
from pathlib import Path
import os
import pty
import select
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
PROMPT = b'mini-redis> '

FUNCTIONAL = (
    ('CONFIG SET maxmemory 10', 'OK'),
    ('SET a "한 글"', 'OK'), ('SET b x', 'OK'),
    ('EXPIRE b 3600', '(integer) 1'), ('GET a', '"한 글"'),
    ('SET c y', 'OK'), ('TTL b', '(integer) -2'), ('EXISTS b', '(integer) 0'),
    ('DBSIZE', '(integer) 2'), ('INFO memory', 'used_memory:10\nmaxmemory:10\nevicted_keys:1'),
    ('DEL a', '(integer) 1'), ('KEYS', '"c"'),
    ('EXPIRE c 3600', '(integer) 1'), ('SET c z', 'OK'),
    ('TTL c', '(integer) -1'), ('INFO memory', 'used_memory:2\nmaxmemory:10\nevicted_keys:1'),
    ('EXPIRE c 1', '(integer) 1'), ('GET c', '(nil)'),
    ('TTL c', '(integer) -2'), ('INFO memory', 'used_memory:0\nmaxmemory:10\nevicted_keys:1'),
)
ERRORS = (
    ('HELLO', "(error) ERR unknown command 'HELLO'"),
    ('GET', "(error) ERR wrong number of arguments for 'GET' command"),
    ('CONFIG SET maxmemory abc', '(error) ERR value is not an integer or out of range'),
    ('CONFIG SET maxmemory 1', 'OK'),
    ('SET aa x', "(error) OOM command not allowed when used_memory > 'maxmemory'"),
    ('DBSIZE', '(integer) 0'),
)


def read_prompt(fd):
    """마지막 실제 프롬프트를 만날 때까지 바이트를 읽는다."""
    data = bytearray()
    deadline = time.monotonic() + 8
    while not data.endswith(PROMPT):
        remaining = deadline - time.monotonic()
        if remaining <= 0 or not select.select([fd], [], [], remaining)[0]:
            raise TimeoutError('CLI prompt not received')
        data.extend(os.read(fd, 8192))
    return bytes(data)


def capture(steps):
    master, slave = pty.openpty()
    process = subprocess.Popen(
        [sys.executable, '-B', '-X', 'utf8', str(ROOT / 'main.py')],
        cwd=ROOT, stdin=slave, stdout=slave, stderr=slave,
    )
    os.close(slave)
    transcript = bytearray()
    try:
        transcript.extend(read_prompt(master))
        for command, expected in steps:
            if command == 'GET c':
                time.sleep(1.15)  # 실제 1초 만료 뒤 다시 GET
            os.write(master, (command + '\n').encode('utf-8'))
            raw = read_prompt(master)
            normalized = raw.decode('utf-8').replace('\r\n', '\n')
            # 실제 에코와 출력이 명세와 일치하는지 비교한다.
            assert normalized == command + '\n' + expected + '\n' + PROMPT.decode(), repr(normalized)
            transcript.extend(raw)
        os.write(master, b'quit\n')
        process.wait(timeout=8)
        assert process.returncode == 0
        try:
            transcript.extend(os.read(master, 8192))
        except OSError:
            pass
        return transcript.decode('utf-8').replace('\r\n', '\n')
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
        os.close(master)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scenario', choices=('functional', 'errors'))
    args = parser.parse_args()
    print(capture(FUNCTIONAL if args.scenario == 'functional' else ERRORS), end='')


if __name__ == '__main__':
    main()
