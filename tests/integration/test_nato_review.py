"""네이토 E02: 한 번의 SET에서 복수 제거 및 연속 초과를 검증한다."""
import unittest

from src.core.ttl_engine import TTLEngine


class NatoReviewTests(unittest.TestCase):
    def test_multiple_evictions_and_repeated_overflow(self):
        engine = TTLEngine(lambda: 0)
        run = engine.execute
        self.assertEqual(run('CONFIG SET maxmemory 6'), 'OK')
        for key in ('a', 'b', 'c'):
            self.assertEqual(run(f'SET {key} x'), 'OK')
        self.assertEqual(run('INFO memory'),
                         'used_memory:6\nmaxmemory:6\nevicted_keys:0')
        self.assertEqual(run('GET a'), '"x"')  # a 최근 사용, b가 제거 1순위
        self.assertEqual(run('SET d xyz'), 'OK')  # 4바이트 추가 → b, c 제거
        self.assertEqual(run('EXISTS b'), '(integer) 0')
        self.assertEqual(run('EXISTS c'), '(integer) 0')
        self.assertEqual(run('EXISTS a'), '(integer) 1')
        self.assertEqual(run('INFO memory'),
                         'used_memory:6\nmaxmemory:6\nevicted_keys:2')
        self.assertEqual(run('SET e q'), 'OK')  # 다시 초과 → a 제거
        self.assertEqual(run('GET a'), '(nil)')
        self.assertEqual(run('INFO memory'),
                         'used_memory:6\nmaxmemory:6\nevicted_keys:3')
        self.assertEqual(run('DBSIZE'), '(integer) 2')
        self.assertEqual(engine.lru.head.data, 'e')
        self.assertEqual(engine.lru.tail.data, 'd')


if __name__ == '__main__':
    unittest.main()
