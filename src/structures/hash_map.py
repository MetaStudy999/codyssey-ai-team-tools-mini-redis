class HashEntry:
    """충돌 체인의 키, 값, 다음 엔트리를 보관한다."""
    def __init__(self, key, value, next_entry=None):
        self.key, self.value, self.next = key, value, next_entry


# 기존 실습에서 사용하는 이름을 별칭으로 보존한다.
Entry = HashEntry


class HashMap:
    """충돌은 체이닝으로 해결하며 부하율 0.75를 초과하면 2배 확장한다."""
    def __init__(self, capacity=4):
        """초기 버킷 수를 받고 빈 해시맵을 만든다. capacity는 양수이다."""
        if capacity < 1:
            raise ValueError('positive capacity required')
        self.buckets = [None] * capacity
        self.count = 0

    def _hash(self, key):
        """UTF-8 각 바이트를 31배 누적해 32비트 해시 값을 계산한다."""
        h = 0
        for byte in key.encode('utf-8'):
            h = (31 * h + byte) & 0xffffffff
        return h

    def _index(self, key):
        """문자열 키의 해시 값을 현재 버킷 수로 나눈 나머지를 반환한다."""
        return self._hash(key) % len(self.buckets)

    def _find(self, key):
        """해당 버킷의 충돌 연결을 따라 키가 같은 엔트리 또는 None을 반환한다."""
        node = self.buckets[self._index(key)]
        while node is not None:
            if node.key == key:
                return node
            node = node.next
        return None

    def put(self, key, value):
        """키가 있으면 값만 바꾸고, 없으면 새 엔트리를 연결한다(반환값 없음)."""
        node = self._find(key)
        if node is not None:
            node.value = value
            return
        index = self._index(key)
        self.buckets[index] = HashEntry(key, value, self.buckets[index])
        self.count += 1
        if self.count * 4 > len(self.buckets) * 3:
            self._resize()

    def _resize(self):
        """버킷을 두 배로 늘리고 모든 기존 엔트리의 위치를 다시 계산한다."""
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
        """키의 저장 값 또는 존재하지 않을 때 None을 반환한다."""
        node = self._find(key)
        return None if node is None else node.value

    def contains(self, key):
        """값이 None이어도 키의 존재 여부를 불리언으로 반환한다."""
        return self._find(key) is not None

    def remove(self, key):
        """지정 키를 체인에서 분리한다. 삭제 성공 여부(True/False)를 반환한다."""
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
        """현재 버킷들을 순회하여 키 목록을 반환한다(정렬 순서 보장 없음)."""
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
        """현재 저장한 키 개수를 정수로 반환한다."""
        return self.count
