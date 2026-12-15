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
