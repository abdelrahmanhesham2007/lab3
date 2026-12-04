import unittest
from calculator import add, subtract, multiply, divide


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(12, 3), 15)

    def test_subtract(self):
        self.assertEqual(subtract(12, 3), 9)

    def test_multiply(self):
        self.assertEqual(multiply(12, 3), 36)

    def test_divide(self):
        self.assertEqual(divide(12, 3), 4)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(12, 0)

    def test_negative_numbers(self):
        self.assertEqual(add(-5, 2), -3)


if __name__ == "__main__":
    unittest.main()
