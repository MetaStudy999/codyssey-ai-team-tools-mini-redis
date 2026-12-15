class MinHeap:
    """(만료 시각, 키) 쌍을 배열에 저장하고 가장 작은 값을 루트에 둔다."""
    def __init__(self):
        self._items = [None] * 4
        self._size = 0

    def size(self):
        """실제 저장된 힙 원소 수를 반환한다(배열 용량과 다르다)."""
        return self._size

    def peek(self):
        """가장 작은 만료 쌍을 삭제 없이 읽고, 비어 있으면 None을 반환한다."""
        return self._items[0] if self._size else None

    def push(self, item):
        """(만료 시각, 키)를 삽입하고 필요하면 배열을 2배 확장한다."""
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
        """최솟값을 꺼내고 힙 순서를 복원한다. 비어 있으면 None이다."""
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
        """새 원소가 부모보다 작으면 교환하며 위로 올린다."""
        while i > 0:
            parent = (i - 1) // 2
            if self._items[parent] <= self._items[i]:
                break
            self._items[parent], self._items[i] = self._items[i], self._items[parent]
            i = parent

    def _heapify_down(self, i):
        """작은 자식과 교환하며 루트 교체 후 힙 순서를 복원한다."""
        while 2 * i + 1 < self._size:
            child = 2 * i + 1
            right = child + 1
            if right < self._size and self._items[right] < self._items[child]:
                child = right
            if self._items[i] <= self._items[child]:
                break
            self._items[i], self._items[child] = self._items[child], self._items[i]
            i = child
