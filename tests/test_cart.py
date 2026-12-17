
import unittest

from cart import (
    add_item,
    remove_item,
    update_quantity,
    calculate_subtotal,
    calculate_totals
)


class TestShoppingCart(unittest.TestCase):

    def setUp(self):
        self.cart = []

    def test_add_item(self):
        add_item(self.cart, "rice", "small", 25)
        self.assertEqual(len(self.cart), 1)

    def test_add_same_item(self):
        add_item(self.cart, "rice", "small", 25)
        add_item(self.cart, "rice", "small", 25)
        self.assertEqual(self.cart[0]["quantity"], 2)

    def test_remove_item(self):
        add_item(self.cart, "rice", "small", 25)
        remove_item(self.cart, "rice", "small")
        self.assertEqual(len(self.cart), 0)

    def test_update_quantity(self):
        add_item(self.cart, "rice", "small", 25)
        update_quantity(self.cart, "rice", "small", 3)
        self.assertEqual(self.cart[0]["quantity"], 3)

    def test_subtotal(self):
        add_item(self.cart, "rice", "small", 25)
        add_item(self.cart, "steak", None, 300)
        self.assertEqual(calculate_subtotal(self.cart), 325)

    def test_tax(self):
        add_item(self.cart, "rice", "small", 100)
        self.assertEqual(calculate_totals(self.cart)["tax"], 10)

    def test_total(self):
        add_item(self.cart, "rice", "small", 100)
        self.assertEqual(calculate_totals(self.cart)["total"], 110)

    def test_empty_cart(self):
        self.assertEqual(calculate_totals(self.cart)["total"], 0)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", 25, 0)


if __name__ == "__main__":
    unittest.main()
