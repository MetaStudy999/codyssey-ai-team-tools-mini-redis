# 명령줄 인터페이스(Command Line Interface, CLI)의 시작점이다.
# 사용자 입력은 여기서 받고, 저장·삭제 등 실제 처리는 TTLEngine에 맡긴다.
from .core.ttl_engine import TTLEngine


def repl(engine=None, reader=input, writer=print):
    """명령 입력·실행·출력을 반복하고 종료까지 한 엔진을 유지한다."""
    # 반복 입력·실행·출력(Read-Eval-Print Loop, REPL) 동안 같은 저장소를 사용한다.
    # engine을 전달하지 않으면 새 엔진을 만들고, 전달하면 그 엔진을 재사용한다.
    # reader와 writer는 기본적으로 input, print이며 시험에서는 다른 함수로 바꿀 수 있다.
    engine = TTLEngine() if engine is None else engine
    while True:
        try:
            # 사용자가 입력한 한 줄(예: SET a 123)을 문자열로 받는다.
            line = reader('mini-redis> ')
        # 입력 종료(EOF) 또는 Ctrl+C를 받으면 오류 메시지 없이 반복문을 끝낸다.
        except (EOFError, KeyboardInterrupt):
            break
        # strip()은 양쪽 공백을 제거한다. 빈 줄은 명령으로 처리하지 않는다.
        if not line.strip():
            continue
        # 대소문자와 앞뒤 공백에 관계없이 exit 또는 quit이면 종료한다.
        if line.strip().lower() in ('exit', 'quit'):
            break
        # 입력 → 엔진의 execute() → 결과 문자열 → 화면 출력 순서이다.
        # 예: SET a 123을 입력하면 OK, GET a를 입력하면 "123"이 출력된다.
        writer(engine.execute(line))


# 이 파일을 직접 모듈로 실행한 경우에만 입력 반복을 시작한다.
# 다른 파일에서 repl을 import할 때는 자동 실행하지 않는다.
if __name__ == '__main__':
    repl()
