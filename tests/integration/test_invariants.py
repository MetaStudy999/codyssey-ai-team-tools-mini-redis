"""구조 개선 후에도 자료구조 간 정합성과 기존 실행 계약을 확인한다."""
import unittest
from unittest.mock import patch

from src.core.engine import CacheEntry, Engine
from src.core.memory_engine import MemoryEngine
from src.core.ttl_engine import TTLEngine
from src.structures.hash_map import HashEntry
from src.structures.linked_list import ListNode


class InvariantTests(unittest.TestCase):
    def setUp(self):
        self.now = 100
        self.engine = TTLEngine(lambda: self.now)

    def assert_consistent(self):
        engine = self.engine
        keys = set(engine.data.keys())
        seen = []
        previous = None
        node = engine.lru.head
        while node is not None:
            self.assertIs(node.prev, previous)
            self.assertNotIn(node.data, seen)
            self.assertIs(engine.data.get(node.data).node, node)
            self.assertIs(node._owner, engine.lru)
            seen.append(node.data)
            previous, node = node, node.next
        self.assertIs(engine.lru.tail, previous)
        self.assertEqual(set(seen), keys)
        self.assertEqual((engine.data.size(), engine.lru.size), (len(keys), len(keys)))
        self.assertEqual(
            engine.used_memory,
            sum(engine.entry_bytes(key, engine.data.get(key).value) for key in keys),
        )
        heap = engine.heap._items
        size = engine.heap.size()
        for index in range(1, size):
            self.assertLessEqual(heap[(index - 1) // 2], heap[index])
        for key in keys:
            entry = engine.data.get(key)
            if entry.expires is not None:
                self.assertIn((entry.expires, key), heap[:size])
        if engine.maxmemory:
            self.assertLessEqual(engine.used_memory, engine.maxmemory)

    def run_command(self, command, result):
        self.assertEqual(self.engine.execute(command), result)
        self.assert_consistent()

    def test_mixed_lru_ttl_delete_and_memory(self):
        for command, result in (
            ('CONFIG SET maxmemory 8', 'OK'),
            ('SET a x', 'OK'),
            ('SET b y', 'OK'),
            ('EXPIRE a 2', '(integer) 1'),
            ('GET a', '"x"'),
            ('SET c abc', 'OK'),
            ('SET d z', 'OK'),
            ('EXPIRE d 1', '(integer) 1'),
            ('DEL c', '(integer) 1'),
        ):
            self.run_command(command, result)
        self.now += 2
        self.run_command('DBSIZE', '(integer) 0')
        self.assertEqual(self.engine.evicted_keys, 1)

    def test_rescheduled_entries_do_not_delete_current_value(self):
        self.run_command('SET key value', 'OK')
        for seconds in range(1, 101):
            self.run_command(f'EXPIRE key {seconds}', '(integer) 1')
        self.assertEqual(self.engine.heap.size(), 100)
        self.now += 99
        self.run_command('GET key', '"value"')
        self.assertEqual(self.engine.heap.size(), 1)
        self.now += 1
        self.run_command('GET key', '(nil)')
        self.assertEqual(self.engine.heap.size(), 0)

    def test_oom_and_failed_operations_keep_state(self):
        self.run_command('CONFIG SET maxmemory 2', 'OK')
        self.run_command('SET a x', 'OK')
        self.run_command('EXPIRE a 10', '(integer) 1')
        result = self.engine.execute('SET a oversized')
        self.assertTrue(result.startswith('(error) OOM'))
        self.run_command('GET a', '"x"')
        self.run_command('TTL a', '(integer) 10')
        self.assertTrue(self.engine.execute('CONFIG SET maxmemory -1').startswith('(error) ERR'))
        self.assert_consistent()

    def test_single_parse_per_command(self):
        import shlex
        with patch('src.core.engine.shlex.split', wraps=shlex.split) as split:
            for command in ('SET k "two words"', 'GET k', 'EXPIRE k 10', 'INFO memory', 'INVALID', '"', ''):
                before = split.call_count
                self.engine.execute(command)
                self.assertEqual(split.call_count, before + 1)

    def test_legacy_import_identity_and_engine_interfaces(self):
        from engine import Entry, Engine as LegacyEngine
        from hash_map import Entry as LegacyHashEntry
        from linked_list import Node
        from ttl_engine import TTLEngine as LegacyTTL
        self.assertIs(Entry, CacheEntry)
        self.assertIs(LegacyHashEntry, HashEntry)
        self.assertIs(Node, ListNode)
        self.assertIs(LegacyEngine, Engine)
        self.assertIs(LegacyTTL, TTLEngine)
        for engine in (Engine(), MemoryEngine(), TTLEngine()):
            self.assertEqual(engine.execute('SET a x'), 'OK')
            self.assertEqual(engine.execute('GET a'), '"x"')
            self.assertEqual(engine.execute('DEL a'), '(integer) 1')
            self.assertEqual(engine.execute('GET a'), '(nil)')
