

import unittest
from io import StringIO
from contextlib import redirect_stdout

from billing import (
    calculate_tax,
    calculate_total,
    print_receipt
)


class TestBilling(unittest.TestCase):

    def test_tax_calculation(self):
        self.assertEqual(calculate_tax(100), 10)

    def test_tax_on_200(self):
        self.assertEqual(calculate_tax(200), 20)

    def test_total_calculation(self):
        self.assertEqual(calculate_total(100), 110)

    def test_zero_tax(self):
        self.assertEqual(calculate_tax(0), 0)

    def test_zero_total(self):
        self.assertEqual(calculate_total(0), 0)

    def test_receipt_with_fixed_price_item(self):

        order = [{
            "item": "steak",
            "size": None,
            "price": 300
        }]

        output = StringIO()

        with redirect_stdout(output):
            print_receipt(order, 300)

        result = output.getvalue()

        self.assertIn("steak: 300 EGP", result)
        self.assertIn("Subtotal: 300.00 EGP", result)
        self.assertIn("Tax (10%): 30.00 EGP", result)
        self.assertIn("Total: 330.00 EGP", result)

    def test_receipt_with_sized_item(self):

        order = [{
            "item": "rice",
            "size": "large",
            "price": 60
        }]

        output = StringIO()

        with redirect_stdout(output):
            print_receipt(order, 60)

        result = output.getvalue()

        self.assertIn("rice (large): 60 EGP", result)

    def test_receipt_with_multiple_items(self):

        order = [
            {
                "item": "rice",
                "size": "small",
                "price": 25
            },
            {
                "item": "steak",
                "size": None,
                "price": 300
            }
        ]

        output = StringIO()

        with redirect_stdout(output):
            print_receipt(order, 325)

        result = output.getvalue()

        self.assertIn("rice (small): 25 EGP", result)
        self.assertIn("steak: 300 EGP", result)
        self.assertIn("Subtotal: 325.00 EGP", result)
        self.assertIn("Tax (10%): 32.50 EGP", result)
        self.assertIn("Total: 357.50 EGP", result)

    def test_empty_receipt(self):

        output = StringIO()

        with redirect_stdout(output):
            print_receipt([], 0)

        result = output.getvalue()

        self.assertIn("Subtotal: 0.00 EGP", result)
        self.assertIn("Tax (10%): 0.00 EGP", result)
        self.assertIn("Total: 0.00 EGP", result)


if __name__ == "__main__":
    unittest.main()
