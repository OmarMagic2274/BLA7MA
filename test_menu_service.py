import unittest

from menu_service import (
    initialize_menu,
    find_item,
    add_menu_item,
    update_price,
    delete_menu_item,
    change_availability
)


class TestMenuService(unittest.TestCase):

    def setUp(self):
        self.items = initialize_menu()

    def test_initialize_menu(self):
        self.assertGreater(len(self.items), 0)

    def test_add_item(self):
        add_menu_item(self.items, "Test Burger", "Sandwiches", 100)
        self.assertIsNotNone(find_item(self.items, "Test Burger"))

    def test_duplicate_item(self):
        name = self.items[0]["name"]
        with self.assertRaises(ValueError):
            add_menu_item(self.items, name, "Meals", 100)

    def test_update_price(self):
        name = self.items[0]["name"]
        update_price(self.items, name, 150)
        self.assertEqual(find_item(self.items, name)["prices"], 150)

    def test_delete_item(self):
        name = self.items[0]["name"]
        delete_menu_item(self.items, name)
        self.assertIsNone(find_item(self.items, name))

    def test_change_availability(self):
        name = self.items[0]["name"]
        change_availability(self.items, name)
        self.assertFalse(find_item(self.items, name)["available"])

    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            add_menu_item(self.items, "Test Meal", "Meals", -50)

    def test_item_not_found(self):
        with self.assertRaises(ValueError):
            delete_menu_item(self.items, "Unknown Item")


if __name__ == "__main__":
    unittest.main()