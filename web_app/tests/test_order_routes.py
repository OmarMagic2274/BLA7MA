
import unittest

from web_app import create_app, db
from web_app.models import User, Order


class TestOrderRoutes(unittest.TestCase):

    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-secret",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False
        })

        self.context = self.app.app_context()
        self.context.push()

        db.create_all()

        self.admin = User(
            username="admin",
            email="admin@test.com",
            role="admin"
        )
        self.admin.set_password("password123")

        self.customer = User(
            username="customer",
            email="customer@test.com",
            role="customer"
        )
        self.customer.set_password("password123")

        db.session.add_all([self.admin, self.customer])
        db.session.commit()

        self.client = self.app.test_client()

    def login_as(self, user):
        with self.client.session_transaction() as session:
            session["_user_id"] = str(user.id)
            session["_fresh"] = True

    def create_order(self):
        order = Order(
            user_id=self.customer.id,
            subtotal=100,
            tax=10,
            total=110,
            status="Confirmed"
        )

        db.session.add(order)
        db.session.commit()

        return order

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.context.pop()

    def test_admin_orders_requires_login(self):
        response = self.client.get("/admin/orders")

        self.assertEqual(response.status_code, 302)

    def test_customer_cannot_view_admin_orders(self):
        self.login_as(self.customer)

        response = self.client.get("/admin/orders")

        self.assertEqual(response.status_code, 403)

    def test_admin_can_view_orders(self):
        self.login_as(self.admin)
        self.create_order()

        response = self.client.get("/admin/orders")

        self.assertEqual(response.status_code, 200)

    def test_admin_can_update_order_status(self):
        self.login_as(self.admin)
        order = self.create_order()

        response = self.client.post(
            "/admin/orders/update",
            data={
                "order_id": order.id,
                "status": "Preparing"
            }
        )

        self.assertEqual(response.status_code, 302)

        updated_order = db.session.get(Order, order.id)

        self.assertEqual(updated_order.status, "Preparing")

    def test_invalid_order_status(self):
        self.login_as(self.admin)
        order = self.create_order()

        response = self.client.post(
            "/admin/orders/update",
            data={
                "order_id": order.id,
                "status": "Unknown"
            },
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)

        updated_order = db.session.get(Order, order.id)

        self.assertEqual(updated_order.status, "Confirmed")
        self.assertIn(b"Invalid order status", response.data)

    def test_update_nonexistent_order(self):
        self.login_as(self.admin)

        response = self.client.post(
            "/admin/orders/update",
            data={
                "order_id": 99999,
                "status": "Delivered"
            }
        )

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
