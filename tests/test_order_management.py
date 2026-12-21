
import unittest
import tempfile
import os

from order import (
    initialize_order_db,
    create_order,
    get_order,
    get_order_history,
    update_order_status
)


class TestOrderManagement(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(
            self.temp_dir.name,
            "test_orders.db"
        )

        initialize_order_db(self.db_path)

        self.items = [{
            "item": "pasta",
            "size": "small",
            "unit_price": 30,
            "quantity": 1
        }]

    def tearDown(self):
        self.temp_dir.cleanup()

    def create_test_order(self):
        return create_order(
            self.items,
            30,
            3,
            33,
            customer_id=1,
            db_path=self.db_path
        )

    def test_create_order(self):
        order = self.create_test_order()

        self.assertIsNotNone(order["id"])
        self.assertEqual(order["total"], 33)
        self.assertEqual(order["status"], "placed")

    def test_get_order(self):
        order = self.create_test_order()

        saved = get_order(order["id"], self.db_path)

        self.assertEqual(saved["id"], order["id"])
        self.assertEqual(saved["total"], 33)

    def test_order_history(self):
        self.create_test_order()

        history = get_order_history(
            customer_id=1,
            db_path=self.db_path
        )

        self.assertEqual(len(history), 1)

    def test_update_status(self):
        order = self.create_test_order()

        updated = update_order_status(
            order["id"],
            "preparing",
            self.db_path
        )

        self.assertEqual(updated["status"], "preparing")

    def test_invalid_status(self):
        order = self.create_test_order()

        with self.assertRaises(ValueError):
            update_order_status(
                order["id"],
                "unknown",
                self.db_path
            )

    def test_missing_order(self):
        self.assertIsNone(
            get_order("INVALID", self.db_path)
        )

    def test_empty_order(self):
        with self.assertRaises(ValueError):
            create_order(
                [], 0, 0, 0,
                db_path=self.db_path
            )


if __name__ == "__main__":
    unittest.main()
