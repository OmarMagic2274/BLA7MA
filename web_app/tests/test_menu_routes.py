
import unittest

from web_app import create_app, db
from web_app.models import User, MenuItem


class TestMenuRoutes(unittest.TestCase):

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

        # Add an item so seed_menu does not overwrite test data.
        item = MenuItem(
            name="existing burger",
            category="Sandwiches",
            prices={"small": 50, "medium": 80},
            available=True
        )

        db.session.add(item)

        # Create admin
        admin = User(
            username="admin",
            email="admin@test.com",
            role="admin"
        )
        admin.set_password("Admin123456")

        # Create normal customer
        customer = User(
            username="customer",
            email="customer@test.com",
            role="customer"
        )
        customer.set_password("Customer123")

        db.session.add_all([admin, customer])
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

    def login_admin(self):
        self.login("admin@test.com", "Admin123456")

    def test_menu_page_loads(self):
        response = self.client.get("/menu")
        self.assertEqual(response.status_code, 200)

    def test_admin_requires_login(self):
        response = self.client.get("/admin/menu")
        self.assertEqual(response.status_code, 302)

    def test_customer_cannot_access_admin(self):
        self.login("customer@test.com", "Customer123")

        response = self.client.get("/admin/menu")

        self.assertEqual(response.status_code, 403)

    def test_admin_can_access_menu_management(self):
        self.login_admin()

        response = self.client.get("/admin/menu")

        self.assertEqual(response.status_code, 200)

    def test_add_menu_item(self):
        self.login_admin()

        response = self.client.post(
            "/admin/menu/add",
            data={
                "name": "test burger",
                "category": "Sandwiches",
                "pricing_type": "single",
                "price": "100"
            }
        )

        self.assertEqual(response.status_code, 302)

        item = MenuItem.query.filter_by(
            name="test burger"
        ).first()

        self.assertIsNotNone(item)
        self.assertEqual(item.prices, 100.0)

    def test_add_duplicate_item(self):
        self.login_admin()

        self.client.post(
            "/admin/menu/add",
            data={
                "name": "existing burger",
                "category": "Sandwiches",
                "pricing_type": "single",
                "price": "100"
            }
        )

        self.assertEqual(
            MenuItem.query.filter_by(
                name="existing burger"
            ).count(),
            1
        )

    def test_add_item_with_invalid_price(self):
        self.login_admin()

        self.client.post(
            "/admin/menu/add",
            data={
                "name": "invalid burger",
                "category": "Sandwiches",
                "pricing_type": "single",
                "price": "-50"
            }
        )

        item = MenuItem.query.filter_by(
            name="invalid burger"
        ).first()

        self.assertIsNone(item)

    def test_update_menu_price(self):
        self.login_admin()

        response = self.client.post(
            "/admin/menu/update",
            data={
                "name": "existing burger",
                "price_small": "60",
                "price_medium": "90"
            }
        )

        self.assertEqual(response.status_code, 302)

        item = MenuItem.query.filter_by(
            name="existing burger"
        ).first()

        self.assertEqual(
            item.prices,
            {"small": 60.0, "medium": 90.0}
        )

    def test_update_nonexistent_item(self):
        self.login_admin()

        response = self.client.post(
            "/admin/menu/update",
            data={
                "name": "unknown item",
                "price": "100"
            }
        )

        self.assertEqual(response.status_code, 302)

    def test_change_availability(self):
        self.login_admin()

        item = MenuItem.query.filter_by(
            name="existing burger"
        ).first()

        self.assertTrue(item.available)

        self.client.post(
            "/admin/menu/availability",
            data={"name": "existing burger"}
        )

        db.session.refresh(item)

        self.assertFalse(item.available)

    def test_delete_menu_item(self):
        self.login_admin()

        self.client.post(
            "/admin/menu/delete",
            data={"name": "existing burger"}
        )

        item = MenuItem.query.filter_by(
            name="existing burger"
        ).first()

        self.assertIsNone(item)


if __name__ == "__main__":
    unittest.main()
