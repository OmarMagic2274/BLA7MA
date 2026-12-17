
import unittest
from app import app


class TestCheckout(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_checkout_success(self):
        with self.client.session_transaction() as session:
            session["cart"] = [{
                "item": "pasta",
                "size": "small",
                "unit_price": 30,
                "quantity": 1
            }]

        response = self.client.post(
            "/checkout",
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Order Confirmed", response.data)

        with self.client.session_transaction() as session:
            self.assertEqual(session["cart"], [])
            self.assertEqual(
                session["last_order"]["total"], 33
            )

    def test_empty_cart_checkout(self):
        response = self.client.post(
            "/checkout",
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Your cart is empty", response.data)

    def test_order_confirmation(self):
        with self.client.session_transaction() as session:
            session["last_order"] = {
                "items": [{
                    "item": "pasta",
                    "size": "small",
                    "unit_price": 30,
                    "quantity": 1
                }],
                "subtotal": 30,
                "tax": 3,
                "total": 33
            }

        response = self.client.get("/order-confirmation")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Order Confirmed", response.data)
        self.assertIn(b"33.00 EGP", response.data)

    def test_confirmation_without_order(self):
        response = self.client.get(
            "/order-confirmation",
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Your cart is empty", response.data)


if __name__ == "__main__":
    unittest.main()
