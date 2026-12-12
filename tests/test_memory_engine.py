import unittest
from memory_engine import MemoryEngine


class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.now = 10
        self.e = MemoryEngine(lambda: self.now)
        self.c = self.e.execute
    def test_original_example(self):
        self.c('CONFIG SET maxmemory 30')
        for line in ('SET user:1 Alice', 'SET user:2 Bob', 'SET user:3 Charlie'):
            self.assertEqual(self.c(line), 'OK')
        self.assertEqual(self.c('GET user:1'), '(nil)')
        self.assertEqual(self.c('INFO memory'), 'used_memory:22\nmaxmemory:30\nevicted_keys:1')
    def test_unicode(self):
        self.c('SET 한 값')
        self.assertEqual(self.e.used_memory, 6)
    def test_equal_limit(self):
        self.c('CONFIG SET maxmemory 2'); self.c('SET a x')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (2, 0))
    def test_lru_touch(self):
        self.c('CONFIG SET maxmemory 4')
        self.c('SET a x'); self.c('SET b y'); self.c('GET a'); self.c('SET c z')
        self.assertEqual(self.c('GET b'), '(nil)')
        self.assertEqual(self.c('GET a'), '"x"')
    def test_oom_preserves_value(self):
        self.c('CONFIG SET maxmemory 2'); self.c('SET a x')
        self.assertTrue(self.c('SET a long').startswith('(error) OOM'))
        self.assertEqual(self.c('GET a'), '"x"')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (2, 0))
    def test_overwrite_delete(self):
        self.c('SET a xx'); self.c('SET a y')
        self.assertEqual(self.e.used_memory, 2)
        self.c('DEL a'); self.assertEqual(self.e.used_memory, 0)
    def test_expiry_not_eviction(self):
        self.c('SET a x'); self.e.schedule_for_test('a', 11); self.now = 11
        self.assertEqual(self.c('GET a'), '(nil)')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (0, 0))
    def test_shrink(self):
        self.c('SET a x'); self.c('SET b y'); self.c('CONFIG SET maxmemory 1')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (0, 2))
    def test_unlimited(self):
        self.c('CONFIG SET maxmemory 0'); self.c('SET a long')
        self.assertEqual(self.e.used_memory, 5)
    def test_invalid_limit(self):
        for value in ('-1', 'abc', '1.5'):
            self.assertTrue(self.c('CONFIG SET maxmemory '+value).startswith('(error)'))
        self.assertEqual(self.e.maxmemory, 0)
