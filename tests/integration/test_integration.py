import ast
import unittest
from pathlib import Path
from ttl_engine import TTLEngine


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.now = 100
        self.e = TTLEngine(lambda: self.now)
        self.c = self.e.execute

    def test_all_commands(self):
        for line, expected in (
            ('SET a x','OK'), ('GET a','"x"'), ('EXISTS a','(integer) 1'),
            ('DBSIZE','(integer) 1'), ('KEYS','"a"'), ('EXPIRE a 2','(integer) 1'),
            ('TTL a','(integer) 2'), ('CONFIG SET maxmemory 2','OK'),
            ('INFO memory','used_memory:2\nmaxmemory:2\nevicted_keys:0'),
            ('DEL a','(integer) 1')):
            self.assertEqual(self.c(line), expected)

    def test_lru_utf8(self):
        self.c('CONFIG SET maxmemory 8'); self.c('SET 한 값'); self.c('SET a x')
        self.c('GET 한'); self.c('SET b y')
        self.assertEqual(self.c('GET a'), '(nil)')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (8, 1))

    def test_expiry_before_eviction(self):
        self.c('CONFIG SET maxmemory 4'); self.c('SET a x'); self.c('EXPIRE a 1')
        self.c('SET b y'); self.now += 1; self.c('SET c z')
        self.assertEqual(self.c('TTL a'), '(integer) -2')
        self.assertEqual((self.e.used_memory, self.e.evicted_keys), (4, 0))

    def test_oom_preserves_ttl(self):
        self.c('CONFIG SET maxmemory 2'); self.c('SET a x'); self.c('EXPIRE a 3')
        self.assertTrue(self.c('SET a long').startswith('(error) OOM'))
        self.assertEqual(self.c('TTL a'), '(integer) 3')
        self.assertEqual(self.c('GET a'), '"x"')

    def test_errors_and_state(self):
        for line in ('BAD','GET','EXPIRE a nope','CONFIG SET maxmemory -1'):
            self.assertTrue(self.c(line).startswith('(error)'))
        self.assertEqual(self.c('DBSIZE'), '(integer) 0')

    def test_source_restrictions(self):
        root = Path(__file__).resolve().parents[2]
        files = sorted(root.joinpath('src').rglob('*.py')) + list(root.glob('*.py'))
        for path in files:
            tree = ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
            for node in ast.walk(tree):
                self.assertFalse(isinstance(node, (ast.Dict, ast.Set, ast.DictComp, ast.SetComp)))
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    self.assertNotIn(node.func.id, ('dict','set'))
                if isinstance(node, ast.Import):
                    self.assertFalse(any(a.name.split('.')[0] in ('collections','heapq') for a in node.names))
                if isinstance(node, ast.ImportFrom):
                    self.assertNotIn((node.module or '').split('.')[0], ('collections','heapq'))
