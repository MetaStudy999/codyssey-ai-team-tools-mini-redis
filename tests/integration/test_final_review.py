"""최종 평가 대비: 직접 엔진 호출 및 드물게 발생하는 실패 경로."""
import unittest
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.check_docs import heading_anchors

from src.core.engine import Engine
from src.core.memory_engine import MemoryEngine
from src.core.ttl_engine import TTLEngine
from src.structures.hash_map import HashMap


class FinalReviewTests(unittest.TestCase):
    def test_basic_engine_overwrite_clears_expiry_and_touches_lru(self):
        now = 10
        engine = Engine(lambda: now)
        self.assertEqual(engine.execute('SET a x'), 'OK')
        self.assertTrue(engine.schedule_for_test('a', 11))
        self.assertEqual(engine.execute('SET b y'), 'OK')
        self.assertEqual(engine.execute('SET a z'), 'OK')
        self.assertIsNone(engine.data.get('a').expires)
        self.assertEqual(engine.lru.head.data, 'a')
        now = 11
        self.assertEqual(engine.execute('GET a'), '"z"')
        self.assertEqual(engine.heap.size(), 0)

    def test_missing_key_helper_does_not_mutate_state(self):
        for engine in (Engine(lambda: 0), MemoryEngine(lambda: 0)):
            with self.subTest(engine=type(engine).__name__):
                self.assertFalse(engine.schedule_for_test('missing', 10))
                self.assertEqual(engine.execute('DEL missing'), '(integer) 0')
                self.assertEqual(engine.data.size(), 0)
                self.assertEqual(engine.heap.size(), 0)
                self.assertIsNone(engine.lru.head)
                if isinstance(engine, MemoryEngine):
                    self.assertEqual(engine.used_memory, 0)

    def test_direct_empty_command_and_memory_command_errors(self):
        engine = TTLEngine(lambda: 0)
        self.assertEqual(engine.execute('   '), '(error) ERR empty command')
        for command in ('CONFIG SET maxmemory', 'CONFIG GET maxmemory 2',
                        'INFO', 'INFO server'):
            with self.subTest(command=command):
                name = command.split()[0]
                self.assertEqual(engine.execute(command),
                    f"(error) ERR wrong number of arguments for '{name}' command")
        self.assertEqual(engine.execute('INFO memory'),
                         'used_memory:0\nmaxmemory:0\nevicted_keys:0')

    def test_invalid_hash_capacity(self):
        for capacity in (0, -1):
            with self.subTest(capacity=capacity):
                with self.assertRaisesRegex(ValueError, 'positive capacity'):
                    HashMap(capacity)

    def test_duplicate_deadline_and_unrelated_key(self):
        now = 0
        engine = TTLEngine(lambda: now)
        for key in ('a', 'b'):
            self.assertEqual(engine.execute(f'SET {key} x'), 'OK')
        for _ in range(4):
            self.assertEqual(engine.execute('EXPIRE a 5'), '(integer) 1')
        self.assertEqual(engine.execute('EXPIRE b 6'), '(integer) 1')
        now = 5
        self.assertEqual(engine.execute('GET a'), '(nil)')
        self.assertEqual(engine.execute('GET b'), '"x"')
        self.assertEqual(engine.execute('INFO memory'),
                         'used_memory:2\nmaxmemory:0\nevicted_keys:0')
        self.assertEqual(engine.heap.size(), 1)
        now = 6
        self.assertEqual(engine.execute('DBSIZE'), '(integer) 0')
        self.assertEqual(engine.used_memory, 0)

    def test_module_cli_error_then_recovery(self):
        root = Path(__file__).resolve().parents[2]
        result = subprocess.run(
            [sys.executable, '-B', '-m', 'src.cli'], cwd=root,
            input='CONFIG GET maxmemory 2\nSET a x\nGET a\nquit\n',
            capture_output=True, text=True, encoding='utf-8', timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertEqual(result.stdout,
            "mini-redis> (error) ERR wrong number of arguments for 'CONFIG' command\n"
            'mini-redis> OK\nmini-redis> "x"\nmini-redis> ')

    def test_heading_anchor_rules(self):
        with TemporaryDirectory() as folder:
            doc = Path(folder) / 'sample.md'
            doc.write_text('## 한글 제목 (GET)\n## 한글 제목 (GET)\n'
                           '```md\n# 가짜 제목\n```\n'
                           '<a id="manual"></a>\n', encoding='utf-8')
            anchors = heading_anchors(doc)
            self.assertEqual(anchors, {'한글-제목-get', '한글-제목-get-1', 'manual'})


if __name__ == '__main__':
    unittest.main()
