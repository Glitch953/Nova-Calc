import math
import unittest

from engine import Calculator, CalcError


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.c = Calculator()

    def test_basic(self):
        self.assertEqual(self.c.calculate("2+3*4"), 14)
        self.assertEqual(self.c.calculate("(2+3)*4"), 20)
        self.assertEqual(self.c.calculate("10/4"), 2.5)
        self.assertEqual(self.c.calculate("7//2"), 3)

    def test_symbols(self):
        self.assertEqual(self.c.calculate("6×7"), 42)
        self.assertEqual(self.c.calculate("8÷2−1"), 3)

    def test_power_and_root(self):
        self.assertEqual(self.c.calculate("2^10"), 1024)
        self.assertEqual(self.c.calculate("√(16)"), 4)
        self.assertAlmostEqual(self.c.calculate("cbrt(27)"), 3)

    def test_percent_and_factorial(self):
        self.assertAlmostEqual(self.c.calculate("50%"), 0.5)
        self.assertAlmostEqual(self.c.calculate("200*10%"), 20)
        self.assertEqual(self.c.calculate("5!"), 120)

    def test_trig(self):
        self.assertAlmostEqual(self.c.calculate("sin(30)"), 0.5)
        self.c.degrees = False
        self.assertAlmostEqual(self.c.calculate("sin(pi/2)"), 1)
        self.assertAlmostEqual(self.c.calculate("atan(1)"), math.pi / 4)

    def test_implicit_multiply(self):
        self.assertAlmostEqual(self.c.calculate("2pi"), 2 * math.pi)
        self.assertEqual(self.c.calculate("2(3+4)"), 14)

    def test_ans_and_history(self):
        self.c.calculate("5+5")
        self.assertEqual(self.c.calculate("ans*2"), 20)
        self.assertEqual(self.c.history[0], ("5+5", "10"))
        self.assertEqual(len(self.c.history), 2)

    def test_memory(self):
        self.c.mem_add(5)
        self.c.mem_add(3)
        self.c.mem_sub(1)
        self.assertEqual(self.c.memory, 7)
        self.c.mem_clear()
        self.assertEqual(self.c.memory, 0)

    def test_show(self):
        self.assertEqual(self.c.show(4.0), "4")
        self.assertEqual(self.c.show(0.1 + 0.2), "0.3")
        self.assertEqual(self.c.show(1 / 3), "0.333333333333")

    def test_bad_input(self):
        bad = ["1/0", "", "2+", "foo(1)", "x+1", "sqrt(-1)", "2**100000",
               "(-1)!", "1.5!", "[1,2]"]
        for expr in bad:
            with self.subTest(expr=expr):
                with self.assertRaises(CalcError):
                    self.c.calculate(expr)

    def test_no_code_runs(self):
        for expr in ["__import__('os')", "open('x','w')", "().__class__"]:
            with self.subTest(expr=expr):
                with self.assertRaises(CalcError):
                    self.c.calculate(expr)


if __name__ == "__main__":
    unittest.main()
