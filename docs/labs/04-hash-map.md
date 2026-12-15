# B5-1 제4장 실습. 해시맵 직접 구현

> 실습 V1.1 · 초판 독립 예제 8/8 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/04-hash-map.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 4.1 — 별도 실습 폴더

```bash
python3 --version
work=$(mktemp -d)
printf 'Practice workspace: %s\n' "$work"
cd "$work"
```

기존 제품 코드를 변경하지 않는다. 실패 시 중단한다. Python 3.8 이상이 필요하다.

## 실습 4.2 — 직접 구현

아래 전체 블록을 복사한다. heredoc은 PY까지의 코드를 새 파일에 쓴다.

```bash
cat > hash_map.py <<'PY'
class Entry:
    def __init__(self, key, value, next_entry=None):
        self.key, self.value, self.next = key, value, next_entry


class HashMap:
    """String-key map with separate chaining and a 0.75 load limit."""
    def __init__(self, capacity=4):
        if capacity < 1:
            raise ValueError('positive capacity required')
        self.buckets = [None] * capacity
        self.count = 0

    def _hash(self, key):
        h = 0
        for byte in key.encode('utf-8'):
            h = (31 * h + byte) & 0xffffffff
        return h

    def _index(self, key):
        return self._hash(key) % len(self.buckets)

    def _find(self, key):
        node = self.buckets[self._index(key)]
        while node is not None:
            if node.key == key:
                return node
            node = node.next
        return None

    def put(self, key, value):
        node = self._find(key)
        if node is not None:
            node.value = value
            return
        index = self._index(key)
        self.buckets[index] = Entry(key, value, self.buckets[index])
        self.count += 1
        if self.count * 4 > len(self.buckets) * 3:
            self._resize()

    def _resize(self):
        old = self.buckets
        self.buckets = [None] * (2 * len(old))
        for head in old:
            node = head
            while node is not None:
                following = node.next
                index = self._index(node.key)
                node.next = self.buckets[index]
                self.buckets[index] = node
                node = following

    def get(self, key):
        node = self._find(key)
        return None if node is None else node.value

    def contains(self, key):
        return self._find(key) is not None

    def remove(self, key):
        index = self._index(key)
        node, prev = self.buckets[index], None
        while node is not None:
            if node.key == key:
                if prev is None:
                    self.buckets[index] = node.next
                else:
                    prev.next = node.next
                node.next = None
                self.count -= 1
                return True
            prev, node = node, node.next
        return False

    def keys(self):
        result = [None] * self.count
        i = 0
        for head in self.buckets:
            node = head
            while node is not None:
                result[i] = node.key
                i += 1
                node = node.next
        return result

    def size(self):
        return self.count
PY
```

Entry는 키·값·다음 참조를 보관한다. _hash는 32비트 다항 누적 해시, _index는 나머지 인덱스, _find는 체인 검색이다. put은 기존 값 갱신과 신규 삽입을 분리한다. _resize는 following으로 원래 연결을 보존하며 노드를 새 버킷에 이동한다. remove는 체인 머리/이웃 연결을 수정한다. keys는 크기가 확정된 배열에 기록한다. size는 카운터를 반환한다.

## 실습 4.3 — 정상·실패·경계 단위 시험

```bash
cat > test_hash_map.py <<'PY'
import unittest
from hash_map import HashMap


class MapTests(unittest.TestCase):
    def test_empty(self):
        m = HashMap()
        self.assertEqual(m.size(), 0)
        self.assertIsNone(m.get('x'))
        self.assertFalse(m.contains('x'))
        self.assertFalse(m.remove('x'))
        self.assertEqual(m.keys(), [])

    def test_update(self):
        m = HashMap()
        m.put('a', 1)
        m.put('a', 2)
        self.assertEqual((m.get('a'), m.size()), (2, 1))

    def test_collision(self):
        m = HashMap()
        self.assertEqual(m._index('a'), m._index('e'))
        m.put('a', 1)
        m.put('e', 2)
        self.assertEqual((m.get('a'), m.get('e')), (1, 2))
        self.assertTrue(m.remove('a'))
        self.assertEqual(m.get('e'), 2)

    def test_chain_head(self):
        m = HashMap()
        m.put('a', 1)
        m.put('e', 2)
        self.assertTrue(m.remove('e'))
        self.assertEqual(m.get('a'), 1)

    def test_threshold(self):
        m = HashMap()
        for key in ('a', 'b', 'c'):
            m.put(key, key)
        self.assertEqual(len(m.buckets), 4)
        m.put('a', 'updated')
        self.assertEqual(len(m.buckets), 4)
        m.put('d', 'd')
        self.assertEqual(len(m.buckets), 8)
        self.assertEqual(m.get('a'), 'updated')

    def test_rehash(self):
        m = HashMap()
        for i in range(100):
            m.put(str(i), i)
        for i in range(100):
            self.assertEqual(m.get(str(i)), i)
        self.assertEqual(m.size(), 100)
        self.assertEqual(len(m.keys()), 100)
        self.assertEqual(len(m.buckets), 256)

    def test_unicode_and_none(self):
        m = HashMap()
        m.put('한글', None)
        self.assertTrue(m.contains('한글'))
        self.assertIsNone(m.get('한글'))
        self.assertTrue(m.remove('한글'))
        self.assertFalse(m.contains('한글'))

    def test_keys_and_delete(self):
        m = HashMap()
        m.put('a', 1)
        m.put('b', 2)
        self.assertCountEqual(m.keys(), ['a', 'b'])
        self.assertTrue(m.remove('a'))
        self.assertFalse(m.remove('a'))
        self.assertEqual(m.keys(), ['b'])


if __name__ == '__main__':
    unittest.main()
PY
python3 -m unittest -v test_hash_map
sha256sum hash_map.py test_hash_map.py
```

unittest는 표준 시험 도구이며 assertEqual, assertTrue 등으로 기대값과 실제 반환값을 비교한다. 시험 도구의 내부 컬렉션 구현은 실제 해시맵 대체와 구분한다. 시험 8건: 빈 맵, 갱신, 충돌, 체인 머리 삭제, 0.75 경계, 100개 키 재해싱, Unicode 및 None, 키 목록/삭제. 예상 Ran 8 tests 및 OK.

## 실습 4.4 — 재현 및 평가 설명

a/e 충돌 및 세 키→네 키의 용량 변화를 직접 설명한다. 시험 결과와 실제 출력, 코드 지문을 보관한다.

실제 독립 검증 기록: 2026-12-12, 별도 컨테이너 Python 3.13.5, python3 -m unittest -v test_hash_map test_commands test_chat_store. 본 모듈 8건 ok, 합산 25건 OK.
- hash_map.py SHA-256: 957f249df1feff84f2bf1b62bc808371da7e7d01090c6e9a42f5a06de1dcfe5d
- test_hash_map.py SHA-256: 70e813d99e424dc2b10a0584051c53bbe5f876044e46bf35568011909826b75e

초판 독립 예제의 Python 3.8 및 사용자 환경 시험은 미실시. 현행 제품은 기준 CI에서 통합 검증 완료. 키는 문자열 계약이며 지원 외 자료형 시험은 후속 범위다.

오류 대응: 모듈 미발견 시 파일 경로를 확인한다. 키 유실 시 _resize의 following 및 새 인덱스를 확인한다. 시험 실패 시 실제 입력·출력과 원인을 기록한다.

## 실제 사용자 수행 기록

- [ ] 8개 시험을 직접 실행하고 결과를 기록한다.
- [ ] E07/E08/E09를 코드와 연결하여 설명한다.
- [ ] 실제 사용자 환경 및 날짜·Git 커밋·출력 기록: 미기록.
- [ ] 사용자 숙달: NOT_VERIFIED (현행 제품 통합은 PASS).

실습 후 원래 저장소로 이동하고 본인이 만든 임시 폴더만 확인하여 정리한다.
