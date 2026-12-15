"""표준 라이브러리만 사용해 in-process 제품 소스의 실행 줄 비율을 측정한다."""
import dis
import json
from pathlib import Path
import sys
import types
import unittest

ROOT = Path(__file__).resolve().parents[1]


def executable_lines(code):
    """실제 바이트코드의 줄 시작 위치를 중첩 함수까지 수집한다."""
    lines = {
        instruction.starts_line
        for instruction in dis.get_instructions(code)
        if instruction.starts_line and instruction.opname not in ('RESUME', 'RETURN_GENERATOR')
    }
    for item in code.co_consts:
        if isinstance(item, types.CodeType):
            lines.update(executable_lines(item))
    return lines


def main():
    sources = sorted((ROOT / 'src').rglob('*.py'))
    files = {str(path): executable_lines(compile(path.read_text(encoding='utf-8'), str(path), 'exec'))
             for path in sources}
    executed = {path: set() for path in files}

    def record(frame, event, arg):
        path = frame.f_code.co_filename
        if event == 'line' and path in executed:
            executed[path].add(frame.f_lineno)
        return record if path in executed else None

    sys.settrace(record)
    try:
        suite = unittest.defaultTestLoader.discover(str(ROOT / 'tests'))
        result = unittest.TextTestRunner(stream=sys.stderr, verbosity=1).run(suite)
    finally:
        sys.settrace(None)
    if not result.wasSuccessful():
        raise SystemExit(1)

    rows = []
    for path, lines in files.items():
        if not lines:
            continue
        hits = lines & executed[path]
        rows.append({'path': str(Path(path).relative_to(ROOT)), 'covered': len(hits),
                     'executable': len(lines), 'uncovered': sorted(lines - hits)})
    covered = sum(row['covered'] for row in rows)
    total = sum(row['executable'] for row in rows)
    print(json.dumps({'python': sys.version.split()[0], 'tests': result.testsRun,
                      'covered': covered, 'executable': total, 'percentage': round(covered / total * 100, 2),
                      'files': rows,
                      'scope': 'src/ only; in-process line events; subprocess and branch coverage excluded'},
                     indent=2, ensure_ascii=False))


if __name__ == '__main__':
    # 스크립트 실행 위치와 상관없이 저장소 루트를 가져오기 경로에 둔다.
    sys.path.insert(0, str(ROOT))
    main()
