# B5-1 제5장 실습. 최소 힙 직접 구현

> 실습 V1.1 · 초판 독립 예제 8/8 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/05-min-heap.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 5.1 — 새 임시 폴더

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
printf 'Practice workspace: %s\n' "$work"
```

Python 3.8 이상인지 확인한다. 생성 또는 이동에 실패하면 중단한다. 기존 제품 파일을 변경하지 않는다.

## 실습 5.2 — 독립 힙 코드 작성

```bash
cat > min_heap.py <<'PY'
class MinHeap:
    """Array heap for (expire_at, key) pairs, with manual growth."""
    def __init__(self):
        self._items = [None] * 4
        self._size = 0

    def size(self):
        return self._size

    def peek(self):
        return self._items[0] if self._size else None

    def push(self, item):
        if self._size == len(self._items):
            larger = [None] * (2 * len(self._items))
            for i in range(self._size):
                larger[i] = self._items[i]
            self._items = larger
        i = self._size
        self._items[i] = item
        self._size += 1
        self._heapify_up(i)

    def pop(self):
        if not self._size:
            return None
        result = self._items[0]
        self._size -= 1
        last = self._items[self._size]
        self._items[self._size] = None
        if self._size:
            self._items[0] = last
            self._heapify_down(0)
        return result

    def _heapify_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self._items[parent] <= self._items[i]:
                break
            self._items[parent], self._items[i] = self._items[i], self._items[parent]
            i = parent

    def _heapify_down(self, i):
        while 2 * i + 1 < self._size:
            child = 2 * i + 1
            right = child + 1
            if right < self._size and self._items[right] < self._items[child]:
                child = right
            if self._items[i] <= self._items[child]:
                break
            self._items[i], self._items[child] = self._items[child], self._items[i]
            i = child
PY
```

_items는 저장 공간, _size는 사용 원소 수다. push에서 수동 확장 후 _heapify_up, pop에서 마지막 원소 이동 후 _heapify_down을 실행한다. //는 정수 나눗셈이다. 튜플 비교를 통해 시간과 키의 동률 순서를 정한다.

## 실습 5.3 — 단위 시험

```bash
cat > test_min_heap.py <<'PY'
import unittest
from min_heap import MinHeap


class HeapTests(unittest.TestCase):
    def setUp(self):
        self.h = MinHeap()

    def drain(self):
        result = []
        while self.h.size():
            result.append(self.h.pop())
        return result

    def test_empty(self):
        self.assertIsNone(self.h.peek())
        self.assertIsNone(self.h.pop())
        self.assertEqual(self.h.size(), 0)

    def test_single(self):
        self.h.push((5, 'a'))
        self.assertEqual(self.h.peek(), (5, 'a'))
        self.assertEqual(self.h.pop(), (5, 'a'))
        self.assertIsNone(self.h.peek())

    def test_up(self):
        for i in (9, 5, 2):
            self.h.push((i, 'a'))
        self.assertEqual(self.h.peek(), (2, 'a'))

    def test_down(self):
        for i in (1, 5, 2, 9, 6, 3):
            self.h.push((i, 'a'))
        self.assertEqual(self.drain(), [(i, 'a') for i in (1, 2, 3, 5, 6, 9)])

    def test_ties(self):
        for item in ((2, 'z'), (2, 'a'), (2, 'a')):
            self.h.push(item)
        self.assertEqual(self.drain(), [(2, 'a'), (2, 'a'), (2, 'z')])

    def test_growth(self):
        for i in range(99, -1, -1):
            self.h.push((i, 'k'))
        self.assertEqual(self.h.size(), 100)
        self.assertEqual(self.drain(), [(i, 'k') for i in range(100)])

    def test_interleave(self):
        self.h.push((3, 'a'))
        self.h.push((7, 'b'))
        self.assertEqual(self.h.pop(), (3, 'a'))
        self.h.push((1, 'c'))
        self.assertEqual(self.drain(), [(1, 'c'), (7, 'b')])

    def test_invariant(self):
        for i in (8, 3, 7, 2, 4, 1, 9):
            self.h.push((i, 'k'))
            for j in range(1, self.h.size()):
                self.assertLessEqual(self.h._items[(j - 1) // 2], self.h._items[j])
        while self.h.size():
            self.h.pop()
            for j in range(1, self.h.size()):
                self.assertLessEqual(self.h._items[(j - 1) // 2], self.h._items[j])
PY
python3 -m unittest -v test_min_heap
sha256sum min_heap.py test_min_heap.py
```

| 시험 | 검증 |
|---|---|
| empty, single | 빈 힙과 단일 원소 |
| up, down | 위·아래 재배치 |
| ties | 동일 시각 및 중복 원소 |
| growth | 100개 원소와 수동 확장 |
| interleave | 삽입/삭제 혼합 |
| invariant | 매 연산 뒤 부모 ≤ 자식 |

예상: Ran 8 tests, OK. 시험의 결과 배열은 시험 관측용이며 실제 힙 저장을 내장 컬렉션으로 대체하지 않는다.

## 실습 5.4 — TTL 우선순위 설명

```bash
python3 - <<'PY'
from min_heap import MinHeap
h = MinHeap()
for pair in ((30, 'c'), (10, 'a'), (20, 'b')):
    h.push(pair)
print('next:', h.peek())
while h.size():
    print(h.pop())
PY
```

예상: next (10,'a'), 이후 10,20,30 순서로 반환한다. 숫자는 가상 시각이며 실제 시간 경과와 만료 삭제를 수행한 것은 아니다.

### 실제 독립 검증 기록

2026-12-12, 별도 컨테이너 Python 3.13.5. python3 -m unittest -v test_min_heap test_graph_log test_auth. 본 모듈 8건 ok, 합산 27건 OK.
- min_heap.py SHA-256: a9fb979d3455aaa8ce436eaca6301f20037e7f4a0fa1416ffa427c874afbcd22
- test_min_heap.py SHA-256: 5547249cb650bd341f31a8447a1ce0c415731cec645d82371b3a1c6430b55c5e

초판 독립 예제의 Python 3.8·사용자 재현은 미검증. 현행 제품 통합은 PASS. 인덱스 오류 시 _size와 배열 용량, 자식 범위를 확인한다. 불변 조건 실패 시 어느 교환 단계가 틀렸는지 비교한다.

## 실제 사용자 수행 기록

- [ ] 8개 시험 직접 실행 및 결과 보관
- [ ] E12의 설명과 힙 코드 연결
- [ ] 환경·날짜·커밋·출력 기록: 미기록
- [ ] E04 현행 TTL 시험 PASS; 사용자 숙달: NOT_VERIFIED

실습 종료 후 원래 저장소로 이동하고 본인이 만든 임시 폴더만 정리한다.
