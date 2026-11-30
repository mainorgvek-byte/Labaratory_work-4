import unittest
from labtogit4.Independentclass import DiscountCalculator


class TestDiscountCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = DiscountCalculator()

    def test_regular_discount(self):
        self.assertEqual(self.calc.apply_discount(1000.0, 15.0), 850.0)

    def test_zero_discount(self):
        self.assertEqual(self.calc.apply_discount(500.0, 0.0), 500.0)

    def test_negative_price_raises(self):
        with self.assertRaises(ValueError):
            self.calc.apply_discount(-10.0, 10.0)

    def test_invalid_discount_raises(self):
        with self.assertRaises(ValueError):
            self.calc.apply_discount(200.0, 150.0)


if __name__ == "__main__":
    unittest.main()