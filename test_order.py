
import unittest

from order import (
    add_item,
    calculate_subtotal,
    display_order
)


class TestOrder(unittest.TestCase):

    def test_add_item(self):
        order = []
        add_item(order, "rice", "small", 25)

        self.assertEqual(len(order), 1)
        self.assertEqual(order[0]["item"], "rice")

    def test_add_multiple_items(self):
        order = []

        add_item(order, "rice", "small", 25)
        add_item(order, "steak", None, 300)

        self.assertEqual(len(order), 2)

    def test_calculate_subtotal(self):
        order = [
            {"item": "rice", "size": "small", "price": 25},
            {"item": "steak", "size": None, "price": 300}
        ]

        self.assertEqual(calculate_subtotal(order), 325)

    def test_empty_order(self):
        order = []

        self.assertEqual(calculate_subtotal(order), 0)

    def test_fixed_price_item(self):
        order = []

        add_item(order, "steak", None, 300)

        self.assertIsNone(order[0]["size"])
        self.assertEqual(order[0]["price"], 300)


if __name__ == "__main__":
    unittest.main()
