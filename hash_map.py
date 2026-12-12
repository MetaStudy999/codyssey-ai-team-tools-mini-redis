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
