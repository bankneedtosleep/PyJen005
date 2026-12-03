import unittest

from add import add


class TestAdd(unittest.TestCase):
    def test_add_positive(self):
        self.assertEqual(add(2, 3), 5.0)

    def test_add_negative(self):
        self.assertEqual(add(-4, -6), -10.0)

    def test_add_mixed_sign(self):
        self.assertEqual(add(-5, 8), 3.0)

    def test_add_zero(self):
        self.assertEqual(add(0, 0), 0.0)

    def test_add_float(self):
        self.assertAlmostEqual(add(1.5, 2.25), 3.75)

    def test_add_numeric_strings(self):
        self.assertEqual(add("10", "32"), 42.0)


if __name__ == "__main__":
    unittest.main()
