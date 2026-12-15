from .core.ttl_engine import TTLEngine


def repl(engine=None, reader=input, writer=print):
    """명령 입력·실행·출력을 반복하고 종료까지 한 엔진을 유지한다."""
    engine = TTLEngine() if engine is None else engine
    while True:
        try:
            line = reader('mini-redis> ')
        except (EOFError, KeyboardInterrupt):
            break
        if not line.strip():
            continue
        if line.strip().lower() in ('exit', 'quit'):
            break
        writer(engine.execute(line))


if __name__ == '__main__':
    repl()
