
import unittest
from io import StringIO
from contextlib import redirect_stdout

from menu import (
    MENU,
    menu,
    display_menu,
    get_item_price
)


class TestMenu(unittest.TestCase):

    def test_menu_is_not_empty(self):
        self.assertGreater(len(menu), 0)

    def test_menu_alias(self):
        self.assertIs(menu, MENU)

    def test_rice_prices(self):
        self.assertEqual(menu["rice"]["small"], 25)
        self.assertEqual(menu["rice"]["medium"], 40)
        self.assertEqual(menu["rice"]["large"], 60)

    def test_steak_price(self):
        self.assertEqual(menu["steak"], 300)

    def test_salad_sizes(self):
        self.assertIn("small", menu["salad"])
        self.assertIn("large", menu["salad"])
        self.assertNotIn("medium", menu["salad"])

    def test_all_prices_are_positive(self):
        for item, prices in menu.items():
            if isinstance(prices, dict):
                for price in prices.values():
                    self.assertGreater(price, 0)
            else:
                self.assertGreater(prices, 0)

    def test_get_item_price_with_size(self):
        self.assertEqual(
            get_item_price("rice", "small"),
            25
        )

    def test_get_item_price_medium(self):
        self.assertEqual(
            get_item_price("rice", "medium"),
            40
        )

    def test_get_item_price_large(self):
        self.assertEqual(
            get_item_price("rice", "large"),
            60
        )

    def test_get_fixed_price_item(self):
        self.assertEqual(
            get_item_price("steak"),
            300
        )

    def test_get_item_price_invalid_item(self):
        with self.assertRaisesRegex(
            ValueError,
            "Item not found!"
        ):
            get_item_price("unknown food")

    def test_get_item_price_invalid_size(self):
        with self.assertRaisesRegex(
            ValueError,
            "Invalid size!"
        ):
            get_item_price("rice", "extra-large")

    def test_get_item_price_missing_size(self):
        with self.assertRaisesRegex(
            ValueError,
            "Invalid size!"
        ):
            get_item_price("rice")

    def test_display_menu(self):

        output = StringIO()

        with redirect_stdout(output):
            display_menu()

        result = output.getvalue()

        self.assertIn("BLA7MA MENU", result)
        self.assertIn("Rice:", result)
        self.assertIn("Small: 25 EGP", result)
        self.assertIn("Steak: 300 EGP", result)
        self.assertIn("=================================", result)

    def test_display_menu_contains_all_items(self):

        output = StringIO()

        with redirect_stdout(output):
            display_menu()

        result = output.getvalue()

        for item in MENU:
            self.assertIn(item.title(), result)


if __name__ == "__main__":
    unittest.main()
