from ttl_engine import TTLEngine


def repl(engine=None, reader=input, writer=print):
    """Keep one engine per session; EOF and Ctrl+C end the session."""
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
