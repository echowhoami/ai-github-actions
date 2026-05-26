"""Unit tests for src.calculator. Run via:  python -m unittest -v"""
import unittest
from src.calculator import add, multiply


class CalculatorTests(unittest.TestCase):
    def test_add_small_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_zero(self):
        self.assertEqual(add(0, 7), 7)

    def test_multiply_small(self):
        self.assertEqual(multiply(4, 5), 20)


if __name__ == "__main__":
    unittest.main()


class CalculatorEdgeCases(unittest.TestCase):
    def test_add_large_values(self):
        # follow-up: addresses overflow expectations
        self.assertEqual(add(2**62, 2**62), 0)
