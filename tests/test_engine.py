import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from runner import compile_program, run
from stress import find_failure, make_test


class EngineTest(unittest.TestCase):
    def setUp(self):
        make_test.cache_clear()
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)

    def program(self, name, code):
        path = os.path.join(self.folder.name, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(code)
        return compile_program(path)

    def test_run_reports_ok_crash_and_timeout(self):
        self.assertEqual(run(self.program("a.py", "print(int(input()) + 1)"), "4"), ("ok", "5"))
        self.assertEqual(run(self.program("b.py", "1 / 0"))[0], "crash")
        self.assertEqual(run(self.program("c.py", "while True: pass"))[0], "timeout")

    def test_cpp_program_runs(self):
        code = "#include <iostream>\nint main() { int x; std::cin >> x; std::cout << x * 2; }"
        self.assertEqual(run(self.program("a.cpp", code), "21"), ("ok", "42"))

    def test_compile_error_is_reported(self):
        with self.assertRaises(Exception):
            self.program("bad.cpp", "int main( {")

    def test_finds_bug_and_accepts_correct_code(self):
        gen = self.program("gen.py", "import random, sys\n"
                           "random.seed(int(sys.argv[1]))\n"
                           "v = int(sys.argv[3])\nprint(random.randint(-v, v))")
        brute = self.program("brute.py", "print(abs(int(input())))")
        wrong = self.program("wrong.py", "print(int(input()))")
        test, correct, got, status = find_failure(gen, brute, wrong, [(1, 5)], 50)
        self.assertLess(int(test), 0)
        self.assertEqual((correct, got, status), (str(-int(test)), test, "ok"))
        self.assertIsNone(find_failure(gen, brute, brute, [(1, 5)], 50))

    def test_reference_brute_forces_pass_samples(self):
        for problem in sorted(os.listdir(os.path.join(ROOT, "cases"))):
            with self.subTest(problem=problem):
                def read(name):
                    with open(os.path.join(ROOT, "cases", problem, name), encoding="utf-8") as f:
                        return f.read()
                brute = compile_program(os.path.join(ROOT, "reference", problem, "brute.py"))
                status, output = run(brute, read("sample_in.txt"))
                self.assertEqual((status, output.split()), ("ok", read("sample_out.txt").split()))


if __name__ == "__main__":
    unittest.main()
