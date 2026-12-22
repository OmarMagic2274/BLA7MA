
import unittest
from io import StringIO
from contextlib import redirect_stdout

from order import (
    add_item,
    calculate_subtotal,
    display_order
)


class TestOrder(unittest.TestCase):

    def setUp(self):
        self.order = []

    def test_add_item(self):

        add_item(
            self.order,
            "rice",
            "small",
            25
        )

        self.assertEqual(len(self.order), 1)
        self.assertEqual(self.order[0]["item"], "rice")
        self.assertEqual(self.order[0]["size"], "small")
        self.assertEqual(self.order[0]["price"], 25)

    def test_add_multiple_items(self):

        add_item(self.order, "rice", "small", 25)
        add_item(self.order, "steak", None, 300)

        self.assertEqual(len(self.order), 2)

    def test_calculate_subtotal(self):

        add_item(self.order, "rice", "small", 25)
        add_item(self.order, "steak", None, 300)

        self.assertEqual(
            calculate_subtotal(self.order),
            325
        )

    def test_empty_order(self):

        self.assertEqual(
            calculate_subtotal(self.order),
            0
        )

    def test_fixed_price_item(self):

        add_item(
            self.order,
            "steak",
            None,
            300
        )

        self.assertIsNone(self.order[0]["size"])
        self.assertEqual(self.order[0]["price"], 300)

    def test_display_order_with_size(self):

        add_item(
            self.order,
            "rice",
            "large",
            60
        )

        output = StringIO()

        with redirect_stdout(output):
            display_order(self.order)

        result = output.getvalue()

        self.assertIn("rice (large): 60 EGP", result)
        self.assertIn("YOUR ORDER", result)

    def test_display_order_without_size(self):

        add_item(
            self.order,
            "steak",
            None,
            300
        )

        output = StringIO()

        with redirect_stdout(output):
            display_order(self.order)

        result = output.getvalue()

        self.assertIn("steak: 300 EGP", result)

    def test_display_multiple_items(self):

        add_item(self.order, "rice", "small", 25)
        add_item(self.order, "steak", None, 300)

        output = StringIO()

        with redirect_stdout(output):
            display_order(self.order)

        result = output.getvalue()

        self.assertIn("rice (small): 25 EGP", result)
        self.assertIn("steak: 300 EGP", result)

    def test_display_empty_order(self):

        output = StringIO()

        with redirect_stdout(output):
            display_order(self.order)

        result = output.getvalue()

        self.assertIn("YOUR ORDER", result)


if __name__ == "__main__":
    unittest.main()
