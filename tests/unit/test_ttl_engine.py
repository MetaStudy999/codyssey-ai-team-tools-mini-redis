import unittest
from ttl_engine import TTLEngine

class TTLTests(unittest.TestCase):
    def setUp(self):
        self.now = 10.0
        self.e = TTLEngine(lambda: self.now)
        self.c = self.e.execute
    def test_missing(self):
        self.assertEqual(self.c('EXPIRE a 3'), '(integer) 0')
        self.assertEqual(self.c('TTL a'), '(integer) -2')
    def test_no_expiry(self):
        self.c('SET a x'); self.assertEqual(self.c('TTL a'), '(integer) -1')
    def test_boundary(self):
        self.c('SET a x'); self.assertEqual(self.c('EXPIRE a 3'), '(integer) 1')
        self.now = 12.9; self.assertEqual(self.c('TTL a'), '(integer) 1')
        self.now = 13; self.assertEqual(self.c('TTL a'), '(integer) -2')
    def test_immediate(self):
        for seconds in (0, -1):
            self.c('SET a x'); self.assertEqual(self.c(f'EXPIRE a {seconds}'), '(integer) 1')
            self.assertEqual(self.c('GET a'), '(nil)')
    def test_overwrite(self):
        self.c('SET a x'); self.c('EXPIRE a 2'); self.c('SET a y'); self.now=13
        self.assertEqual(self.c('TTL a'), '(integer) -1')
        self.assertEqual(self.c('GET a'), '"y"')
    def test_delete_reinsert(self):
        self.c('SET a x'); self.c('EXPIRE a 2'); self.c('DEL a'); self.c('SET a y'); self.now=12
        self.assertEqual(self.c('GET a'), '"y"')
    def test_reschedule(self):
        self.c('SET a x'); self.c('EXPIRE a 2'); self.c('EXPIRE a 5'); self.now=12
        self.assertEqual(self.c('TTL a'), '(integer) 3')
        self.now=15; self.assertEqual(self.c('GET a'), '(nil)')
    def test_multiple(self):
        self.c('SET a x'); self.c('SET b y'); self.c('EXPIRE a 2'); self.c('EXPIRE b 2'); self.now=12
        self.assertEqual(self.c('DBSIZE'), '(integer) 0')
        self.assertEqual(self.c('KEYS'), '(empty array)')
    def test_accounting(self):
        self.c('SET a x'); self.c('SET b y'); self.c('EXPIRE a 2'); self.now=12
        self.assertEqual(self.c('GET a'), '(nil)')
        self.assertEqual((self.e.used_memory,self.e.evicted_keys,self.e.lru.head.data), (2,0,'b'))
    def test_evict_then_reinsert(self):
        self.c('CONFIG SET maxmemory 2'); self.c('SET a x'); self.c('EXPIRE a 2'); self.c('SET b y'); self.c('SET a z'); self.now=12
        self.assertEqual(self.c('GET a'), '"z"'); self.assertEqual(self.e.evicted_keys,2)
    def test_invalid(self):
        for line in ('EXPIRE a x','EXPIRE a 1.5','EXPIRE a 9223372036854775808','TTL','EXPIRE a'):
            self.assertTrue(self.c(line).startswith('(error)'))
