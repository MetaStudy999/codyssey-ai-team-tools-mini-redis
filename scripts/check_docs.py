"""현재 안내 문서의 로컬 링크, 12장 실습, 공식 평가 ID 연결을 확인한다."""
from pathlib import Path
import re
import unicodedata
from functools import lru_cache
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)')


def content_lines(path):
    """코드 블록을 제외한 Markdown 줄과 줄 번호를 제공한다."""
    fenced = None
    for no, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        fence = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if fence:
            marker = fence.group(1)
            if fenced is None:
                fenced = marker
            elif marker[0] == fenced[0] and len(marker) >= len(fenced):
                fenced = None
            continue
        if fenced is None:
            yield no, line


@lru_cache(maxsize=None)
def heading_anchors(path):
    """현재 문서의 ATX 제목(#) 및 명시적 HTML 앵커를 확인한다.

    GitHub의 일반적인 제목 규칙(소문자, 문장부호 제거, 공백을 하이픈으로,
    중복 번호)을 적용한다. 외부 링크와 복잡한 HTML은 검사 대상이 아니다.
    """
    anchors = set()
    for _, line in content_lines(path):
        anchors.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', line))
        heading = re.match(r'^ {0,3}#{1,6}\s+(.+?)\s*#*$', line)
        if not heading:
            continue
        name = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', heading.group(1))
        name = ''.join(c for c in name.lower()
                       if c in '-_' or c.isspace() or unicodedata.category(c)[0] in 'LMN')
        slug = name.replace(' ', '-')
        anchor, suffix = slug, 1
        while anchor in anchors:
            anchor = f'{slug}-{suffix}'
            suffix += 1
        anchors.add(anchor)
    return anchors


def check():
    errors = []
    count = 0
    files = [ROOT / 'README.md', *sorted((ROOT / 'docs').rglob('*.md')),
             *sorted((ROOT / 'assets').rglob('*.md')), ROOT / 'benchmarks/README.md']
    fragments = 0
    for path in files:
        for no, line in content_lines(path):
            for destination in LINK.findall(line):
                uri = urlsplit(destination)
                if uri.scheme or uri.netloc:
                    continue
                candidate = (path.parent / unquote(uri.path)).resolve() if uri.path else path
                if uri.path:
                    count += 1
                    if not candidate.exists():
                        errors.append(f'{path.relative_to(ROOT)}:{no} missing {destination}')
                        continue
                if uri.fragment and candidate.is_file() and candidate.suffix.lower() == '.md':
                    fragments += 1
                    if unquote(uri.fragment) not in heading_anchors(candidate):
                        errors.append(f'{path.relative_to(ROOT)}:{no} missing heading {destination}')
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
    print(f'PASS: {count} local link paths; {fragments} Markdown heading anchors; 12 chapters + 12 labs; 17 evaluation IDs in 5 documents.')


if __name__ == '__main__':
    check()
