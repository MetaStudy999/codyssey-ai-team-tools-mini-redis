import unittest
from linked_list import DoublyLinkedList


def verify(lst, expected):
    """Test-only linear walk; never used by O(1) production operations."""
    values = []
    node, previous = lst.head, None
    for _ in range(lst.size):
        assert node is not None and node.prev is previous
        assert node._owner is lst
        values.append(node.data)
        previous, node = node, node.next
    assert node is None and previous is lst.tail
    assert values == expected and len(expected) == lst.size
    node, following = lst.tail, None
    for _ in range(lst.size):
        assert node is not None and node.next is following
        following, node = node, node.prev
    assert node is None and following is lst.head


class ListTests(unittest.TestCase):
    def setUp(self):
        self.lst = DoublyLinkedList()

    def test_empty(self):
        self.assertIsNone(self.lst.remove_front())
        self.assertIsNone(self.lst.remove_back())
        verify(self.lst, [])

    def test_single_front(self):
        a = self.lst.insert_front('A')
        self.assertIs(self.lst.head, a)
        self.assertIs(self.lst.tail, a)
        self.assertEqual(self.lst.remove_back(), 'A')
        verify(self.lst, [])

    def test_single_back(self):
        self.lst.insert_back('A')
        self.assertEqual(self.lst.remove_front(), 'A')
        verify(self.lst, [])

    def test_insert_both(self):
        self.lst.insert_front('B')
        self.lst.insert_front('A')
        self.lst.insert_back('C')
        verify(self.lst, ['A', 'B', 'C'])

    def test_remove_middle(self):
        self.lst.insert_back('A')
        b = self.lst.insert_back('B')
        self.lst.insert_back('C')
        self.assertEqual(self.lst.remove_node(b), 'B')
        self.assertIsNone(b.prev)
        self.assertIsNone(b.next)
        verify(self.lst, ['A', 'C'])

    def test_remove_ends(self):
        for value in ('A', 'B', 'C'):
            self.lst.insert_back(value)
        self.assertEqual(self.lst.remove_front(), 'A')
        self.assertEqual(self.lst.remove_back(), 'C')
        verify(self.lst, ['B'])

    def test_move_middle(self):
        self.lst.insert_back('A')
        b = self.lst.insert_back('B')
        self.lst.insert_back('C')
        self.assertIs(self.lst.move_to_front(b), b)
        verify(self.lst, ['B', 'A', 'C'])

    def test_move_tail_and_head(self):
        self.lst.insert_back('A')
        b = self.lst.insert_back('B')
        self.lst.move_to_front(b)
        self.lst.move_to_front(b)
        verify(self.lst, ['B', 'A'])

    def test_foreign_and_stale(self):
        other = DoublyLinkedList()
        foreign = other.insert_back('X')
        with self.assertRaises(ValueError):
            self.lst.remove_node(foreign)
        local = self.lst.insert_back('Y')
        self.lst.remove_node(local)
        with self.assertRaises(ValueError):
            self.lst.move_to_front(local)
        verify(self.lst, [])
        verify(other, ['X'])

    def test_duplicate_values(self):
        a = self.lst.insert_back('same')
        b = self.lst.insert_back('same')
        self.lst.remove_node(a)
        self.assertIs(self.lst.head, b)
        verify(self.lst, ['same'])


if __name__ == '__main__':
    unittest.main()
