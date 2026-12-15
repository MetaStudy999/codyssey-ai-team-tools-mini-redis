import unittest
from main import repl
from ttl_engine import TTLEngine


class ReplTests(unittest.TestCase):
    def run_lines(self, lines, end=EOFError):
        values = iter(lines)
        out, prompts = [], []
        def reader(prompt):
            prompts.append(prompt)
            try:
                return next(values)
            except StopIteration:
                raise end()
        repl(TTLEngine(lambda: 10), reader, out.append)
        self.assertTrue(all(p == 'mini-redis> ' for p in prompts))
        return out

    def test_basic(self):
        self.assertEqual(self.run_lines(['SET a x','GET a','EXISTS a','DBSIZE','KEYS','DEL a','GET a','exit']), ['OK','"x"','(integer) 1','(integer) 1','"a"','(integer) 1','(nil)'])
    def test_quoted(self):
        self.assertEqual(self.run_lines(['SET a "hello world"','GET a','quit']), ['OK','"hello world"'])
    def test_unknown(self):
        self.assertEqual(self.run_lines(['BOGUS','DBSIZE']), ["(error) ERR unknown command 'BOGUS'",'(integer) 0'])
    def test_arity(self):
        self.assertEqual(self.run_lines(['GET']), ["(error) ERR wrong number of arguments for 'GET' command"])
    def test_integer(self):
        self.assertEqual(self.run_lines(['EXPIRE a nope']), ['(error) ERR value is not an integer or out of range'])
    def test_oom(self):
        self.assertEqual(self.run_lines(['CONFIG SET maxmemory 1','SET a x','DBSIZE']), ['OK',"(error) OOM command not allowed when used_memory > 'maxmemory'",'(integer) 0'])
    def test_ttl_info(self):
        self.assertEqual(self.run_lines(['SET a x','EXPIRE a 3','TTL a','INFO memory']), ['OK','(integer) 1','(integer) 3','used_memory:2\nmaxmemory:0\nevicted_keys:0'])
    def test_empty_and_exit(self):
        self.assertEqual(self.run_lines([' ','QUIT','SET a x']), [])
    def test_ctrl_c(self):
        self.assertEqual(self.run_lines(['DBSIZE'], KeyboardInterrupt), ['(integer) 0'])
    def test_bad_quote(self):
        self.assertEqual(self.run_lines(['SET a "','DBSIZE']), ['(error) ERR invalid quoting','(integer) 0'])
