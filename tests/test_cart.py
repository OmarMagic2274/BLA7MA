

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

    # ADD ITEM TESTS

    def test_add_item(self):
        add_item(self.cart, "rice", "small", 25)
        self.assertEqual(len(self.cart), 1)

    def test_add_same_item(self):
        add_item(self.cart, "rice", "small", 25)
        add_item(self.cart, "rice", "small", 25)
        self.assertEqual(self.cart[0]["quantity"], 2)

    def test_add_different_sizes(self):
        add_item(self.cart, "rice", "small", 25)
        add_item(self.cart, "rice", "large", 50)
        self.assertEqual(len(self.cart), 2)

    def test_invalid_item_name(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "", "small", 25)

    def test_whitespace_item_name(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "   ", "small", 25)

    # PRICE VALIDATION TESTS

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", -10)

    def test_zero_price(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", 0)

    def test_boolean_price(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", True)

    def test_infinite_price(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", float("inf"))

    def test_nan_price(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", float("nan"))

    # QUANTITY TESTS

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", 25, 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", 25, -2)

    def test_boolean_quantity(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", 25, True)

    def test_float_quantity(self):
        with self.assertRaises(ValueError):
            add_item(self.cart, "rice", "small", 25, 2.5)

    # REMOVE ITEM TESTS

    def test_remove_item(self):
        add_item(self.cart, "rice", "small", 25)
        remove_item(self.cart, "rice", "small")
        self.assertEqual(len(self.cart), 0)

    def test_remove_nonexistent_item(self):
        with self.assertRaises(ValueError):
            remove_item(self.cart, "rice", "small")

    # UPDATE QUANTITY TESTS

    def test_update_quantity(self):
        add_item(self.cart, "rice", "small", 25)
        update_quantity(self.cart, "rice", "small", 3)
        self.assertEqual(self.cart[0]["quantity"], 3)

    def test_update_invalid_quantity(self):
        add_item(self.cart, "rice", "small", 25)
        with self.assertRaises(ValueError):
            update_quantity(self.cart, "rice", "small", 0)

    def test_update_boolean_quantity(self):
        add_item(self.cart, "rice", "small", 25)
        with self.assertRaises(ValueError):
            update_quantity(self.cart, "rice", "small", True)

    def test_update_nonexistent_item(self):
        with self.assertRaises(ValueError):
            update_quantity(self.cart, "rice", "small", 3)

    # CALCULATION TESTS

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
        totals = calculate_totals(self.cart)
        self.assertEqual(totals["subtotal"], 0)
        self.assertEqual(totals["tax"], 0)
        self.assertEqual(totals["total"], 0)

    def test_multiple_items_total(self):
        add_item(self.cart, "rice", "small", 100, 2)
        add_item(self.cart, "steak", None, 200, 1)

        totals = calculate_totals(self.cart)

        self.assertEqual(totals["subtotal"], 400)
        self.assertEqual(totals["tax"], 40)
        self.assertEqual(totals["total"], 440)


if __name__ == "__main__":
    unittest.main()
