
import unittest

from web_app import create_app, db
from web_app.models import User, MenuItem


class TestCartRoutes(unittest.TestCase):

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
            username="customer",
            email="customer@test.com",
            role="customer"
        )
        self.user.set_password("Customer123")

        self.available_item = MenuItem(
            name="burger",
            category="Sandwiches",
            prices={
                "small": 50,
                "medium": 80,
                "large": 120
            },
            available=True
        )

        self.unavailable_item = MenuItem(
            name="pizza",
            category="Pizza",
            prices={
                "small": 100,
                "large": 180
            },
            available=False
        )

        self.fixed_price_item = MenuItem(
            name="steak",
            category="Main Course",
            prices=300,
            available=True
        )

        db.session.add_all([
            self.user,
            self.available_item,
            self.unavailable_item,
            self.fixed_price_item
        ])

        db.session.commit()

    def tearDown(self):

        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def login(self):

        return self.client.post(
            "/login",
            data={
                "email": "customer@test.com",
                "password": "Customer123"
            },
            follow_redirects=True
        )

    def test_home_redirects_guest_to_login(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.location)

    def test_home_redirects_logged_user_to_dashboard(self):

        self.login()

        response = self.client.get("/")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/dashboard", response.location)

    def test_cart_requires_login(self):

        response = self.client.get("/cart")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.location)

    def test_view_cart_success(self):

        self.login()

        with self.client.session_transaction() as session:
            session["cart"] = [{
                "item": "burger",
                "size": "small",
                "unit_price": 50,
                "quantity": 2
            }]

        response = self.client.get("/cart")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Burger", response.data)
        self.assertIn(b"100.00", response.data)

    def test_add_item_success(self):

        self.login()

        response = self.client.post(
            "/cart/add",
            data={
                "item": "burger",
                "size": "small"
            }
        )

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:

            cart = session["cart"]

            self.assertEqual(len(cart), 1)
            self.assertEqual(cart[0]["item"], "burger")
            self.assertEqual(cart[0]["size"], "small")
            self.assertEqual(cart[0]["unit_price"], 50)
            self.assertEqual(cart[0]["quantity"], 1)

    def test_add_fixed_price_item(self):

        self.login()

        self.client.post(
            "/cart/add",
            data={
                "item": "steak"
            }
        )

        with self.client.session_transaction() as session:

            cart = session["cart"]

            self.assertEqual(len(cart), 1)
            self.assertEqual(cart[0]["unit_price"], 300)
            self.assertIsNone(cart[0]["size"])

    def test_add_nonexistent_item(self):

        self.login()

        response = self.client.post(
            "/cart/add",
            data={
                "item": "unknown food",
                "size": "small"
            },
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Item not found.", response.data)

        with self.client.session_transaction() as session:
            self.assertEqual(session.get("cart", []), [])

    def test_add_unavailable_item(self):

        self.login()

        response = self.client.post(
            "/cart/add",
            data={
                "item": "pizza",
                "size": "small"
            },
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"This item is unavailable.",
            response.data
        )

        with self.client.session_transaction() as session:
            self.assertEqual(session.get("cart", []), [])

    def test_add_item_with_invalid_size(self):

        self.login()

        response = self.client.post(
            "/cart/add",
            data={
                "item": "burger",
                "size": "extra-large"
            },
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"Please select a valid size.",
            response.data
        )

        with self.client.session_transaction() as session:
            self.assertEqual(session.get("cart", []), [])

    def test_update_cart_quantity(self):

        self.login()

        with self.client.session_transaction() as session:
            session["cart"] = [{
                "item": "burger",
                "size": "small",
                "unit_price": 50,
                "quantity": 1
            }]

        response = self.client.post(
            "/cart/update",
            data={
                "item": "burger",
                "size": "small",
                "quantity": "3"
            }
        )

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertEqual(
                session["cart"][0]["quantity"],
                3
            )

    def test_update_cart_invalid_quantity(self):

        self.login()

        with self.client.session_transaction() as session:
            session["cart"] = [{
                "item": "burger",
                "size": "small",
                "unit_price": 50,
                "quantity": 1
            }]

        response = self.client.post(
            "/cart/update",
            data={
                "item": "burger",
                "size": "small",
                "quantity": "0"
            },
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Invalid quantity.", response.data)

        with self.client.session_transaction() as session:
            self.assertEqual(
                session["cart"][0]["quantity"],
                1
            )

    def test_remove_cart_item(self):

        self.login()

        with self.client.session_transaction() as session:
            session["cart"] = [{
                "item": "burger",
                "size": "small",
                "unit_price": 50,
                "quantity": 2
            }]

        response = self.client.post(
            "/cart/remove",
            data={
                "item": "burger",
                "size": "small"
            }
        )

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertEqual(session["cart"], [])

    def test_remove_nonexistent_cart_item(self):

        self.login()

        response = self.client.post(
            "/cart/remove",
            data={
                "item": "unknown",
                "size": "small"
            },
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Item not found.", response.data)


if __name__ == "__main__":
    unittest.main()
