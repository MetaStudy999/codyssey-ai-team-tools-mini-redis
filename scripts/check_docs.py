"""현재 안내 문서의 로컬 링크, 12장 실습, 공식 평가 ID 연결을 확인한다."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)')


def check():
    errors = []
    count = 0
    files = [ROOT / 'README.md', *sorted((ROOT / 'docs').rglob('*.md')),
             *sorted((ROOT / 'assets').rglob('*.md')), ROOT / 'benchmarks/README.md']
    for path in files:
        fenced = False
        for no, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if line.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
                continue
            if fenced:
                continue
            for destination in LINK.findall(line):
                uri = urlsplit(destination)
                if uri.scheme or uri.netloc or not uri.path:
                    continue
                candidate = (path.parent / unquote(uri.path)).resolve()
                count += 1
                if not candidate.exists():
                    errors.append(f'{path.relative_to(ROOT)}:{no} missing {destination}')
    for folder in ('chapters', 'labs'):
        actual = sorted(p.name[:2] for p in (ROOT / 'docs' / folder).glob('*.md'))
        if actual != [f'{i:02}' for i in range(1, 13)]:
            errors.append(f'{folder}: expected chapters 01–12, got {actual}')
    for filename in ('traceability.md', 'EVALUATION_GUIDE.md', 'answers.md', 'evidence.md', 'reproduction.md'):
        text = (ROOT / 'docs/evaluation' / filename).read_text(encoding='utf-8')
        for i in range(1, 18):
            if f'B5-1-E{i:02}'.casefold() not in text.casefold():
                errors.append(f'{filename}: missing E{i:02}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'PASS: {count} local link paths; 12 chapters + 12 labs; 17 evaluation IDs in 5 documents.')


if __name__ == '__main__':
    check()
