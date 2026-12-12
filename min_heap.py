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
