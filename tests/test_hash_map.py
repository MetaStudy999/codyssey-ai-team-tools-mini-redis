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
