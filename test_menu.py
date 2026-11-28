
import unittest
from menu import menu


class TestMenu(unittest.TestCase):

    def test_menu_is_not_empty(self):
        self.assertGreater(len(menu), 0)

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


if __name__ == "__main__":
    unittest.main()
