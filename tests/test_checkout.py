
import unittest

from web_app import create_app, db
from web_app.models import User, Order, OrderItem


class TestCheckout(unittest.TestCase):

    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-secret-key",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False
        })

        self.app_context = self.app.app_context()
        self.app_context.push()

        db.create_all()
        self.client = self.app.test_client()

        self.user = User(
            username="omar",
            email="omar@test.com",
            role="customer"
        )
        self.user.set_password("password123")

        db.session.add(self.user)
        db.session.commit()

        self.client.post(
            "/login",
            data={
                "email": "omar@test.com",
                "password": "password123"
            },
            follow_redirects=True
        )

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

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
        self.assertIn(b"Order Confirmed!", response.data)

        with self.client.session_transaction() as session:
            order_id = session["last_order_id"]
            self.assertEqual(session["cart"], [])

        order = db.session.get(Order, order_id)

        self.assertIsNotNone(order)
        self.assertEqual(order.subtotal, 30)
        self.assertEqual(order.tax, 3)
        self.assertEqual(order.total, 33)
        self.assertEqual(order.user_id, self.user.id)

        self.assertEqual(len(order.items), 1)
        self.assertEqual(order.items[0].item_name, "pasta")

    def test_empty_cart_checkout(self):

        response = self.client.post(
            "/checkout",
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Your cart is empty", response.data)

        self.assertEqual(Order.query.count(), 0)

    def test_order_confirmation(self):

        order = Order(
            user_id=self.user.id,
            subtotal=30,
            tax=3,
            total=33,
            status="Confirmed"
        )

        db.session.add(order)
        db.session.flush()

        item = OrderItem(
            order_id=order.id,
            item_name="pasta",
            size="small",
            unit_price=30,
            quantity=1
        )

        db.session.add(item)
        db.session.commit()

        with self.client.session_transaction() as session:
            session["last_order_id"] = order.id

        response = self.client.get(
            "/order-confirmation"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Order Confirmed!", response.data)
        self.assertIn(b"33.00 EGP", response.data)

    def test_confirmation_without_order(self):

        response = self.client.get(
            "/order-confirmation",
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Your Cart", response.data)
        self.assertIn(b"No recent order found.", response.data)


if __name__ == "__main__":
    unittest.main()
