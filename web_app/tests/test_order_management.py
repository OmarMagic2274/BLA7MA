
import unittest

from web_app import create_app, db
from web_app.models import User, Order


class TestOrderManagement(unittest.TestCase):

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

        self.customer = User(
            username="customer",
            email="customer@test.com",
            role="customer"
        )
        self.customer.set_password("Customer123")

        self.admin = User(
            username="admin",
            email="admin@test.com",
            role="admin"
        )
        self.admin.set_password("Admin123456")

        db.session.add_all([
            self.customer,
            self.admin
        ])

        db.session.commit()

    def tearDown(self):

        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def login(self, email, password):

        return self.client.post(
            "/login",
            data={
                "email": email,
                "password": password
            },
            follow_redirects=True
        )

    def login_customer(self):

        return self.login(
            "customer@test.com",
            "Customer123"
        )

    def login_admin(self):

        self.client.post("/logout")

        return self.login(
            "admin@test.com",
            "Admin123456"
        )

    def place_test_order(self):

        self.login_customer()

        with self.client.session_transaction() as session:

            session["cart"] = [{
                "item": "test burger",
                "size": "small",
                "unit_price": 50,
                "quantity": 2
            }]

        return self.client.post(
            "/checkout",
            follow_redirects=True
        )

    def test_checkout_saves_order(self):

        self.place_test_order()

        order = Order.query.first()

        self.assertIsNotNone(order)
        self.assertEqual(order.subtotal, 100)
        self.assertEqual(order.tax, 10)
        self.assertEqual(order.total, 110)
        self.assertEqual(order.user_id, self.customer.id)

    def test_checkout_saves_order_items(self):

        self.place_test_order()

        order = Order.query.first()

        self.assertEqual(len(order.items), 1)
        self.assertEqual(order.items[0].item_name, "test burger")
        self.assertEqual(order.items[0].quantity, 2)
        self.assertEqual(order.items[0].unit_price, 50)

    def test_checkout_clears_cart(self):

        self.place_test_order()

        with self.client.session_transaction() as session:
            self.assertEqual(session.get("cart"), [])

    def test_confirmation_page(self):

        response = self.place_test_order()

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Order Confirmed!", response.data)
        self.assertIn(b"Test Burger", response.data)

    def test_dashboard_shows_customer_orders(self):

        self.place_test_order()

        response = self.client.get("/dashboard")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Complete Order History", response.data)
        self.assertIn(b"110.00", response.data)

    def test_admin_can_view_orders(self):

        self.place_test_order()
        self.login_admin()

        response = self.client.get("/admin/orders")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Order Management", response.data)

    def test_admin_can_update_order_status(self):

        self.place_test_order()
        order = Order.query.first()

        self.login_admin()

        response = self.client.post(
            "/admin/orders/update",
            data={
                "order_id": order.id,
                "status": "Preparing"
            }
        )

        self.assertEqual(response.status_code, 302)

        db.session.refresh(order)

        self.assertEqual(order.status, "Preparing")

    def test_customer_cannot_view_admin_orders(self):

        self.login_customer()

        response = self.client.get("/admin/orders")

        self.assertEqual(response.status_code, 403)

    def test_customer_cannot_update_order_status(self):

        self.place_test_order()
        order = Order.query.first()

        self.login_customer()

        response = self.client.post(
            "/admin/orders/update",
            data={
                "order_id": order.id,
                "status": "Cancelled"
            }
        )

        self.assertEqual(response.status_code, 403)

        db.session.refresh(order)

        self.assertNotEqual(order.status, "Cancelled")

    def test_invalid_order_status(self):

        self.place_test_order()
        order = Order.query.first()

        self.login_admin()

        self.client.post(
            "/admin/orders/update",
            data={
                "order_id": order.id,
                "status": "Unknown"
            }
        )

        db.session.refresh(order)

        self.assertEqual(order.status, "Confirmed")


if __name__ == "__main__":
    unittest.main()
