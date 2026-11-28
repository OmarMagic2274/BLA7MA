
import unittest

from billing import calculate_tax, calculate_total


class TestBilling(unittest.TestCase):

    def test_tax_calculation(self):
        self.assertAlmostEqual(calculate_tax(100), 10)

    def test_total_calculation(self):
        self.assertAlmostEqual(calculate_total(100), 110)

    def test_zero_tax(self):
        self.assertAlmostEqual(calculate_tax(0), 0)

    def test_zero_total(self):
        self.assertAlmostEqual(calculate_total(0), 0)

    def test_tax_on_200(self):
        self.assertAlmostEqual(calculate_tax(200), 20)


if __name__ == "__main__":
    unittest.main()
