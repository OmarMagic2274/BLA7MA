
import unittest
from unittest.mock import patch

from web_app import create_app, db
from web_app.models import User, MenuItem


class TestMenuExtra(unittest.TestCase):

    def setUp(self):

        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-secret-key",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False
        })

        self.context = self.app.app_context()
        self.context.push()

        db.create_all()

        self.client = self.app.test_client()

        self.admin = User(
            username="admin",
            email="admin@test.com",
            role="admin"
        )
        self.admin.set_password("Admin123456")

        self.customer = User(
            username="customer",
            email="customer@test.com",
            role="customer"
        )
        self.customer.set_password("Customer123")

        self.item = MenuItem(
            name="burger",
            category="Sandwiches",
            prices={"small": 50, "medium": 80},
            available=True
        )

        db.session.add_all([
            self.admin,
            self.customer,
            self.item
        ])

        db.session.commit()

    def tearDown(self):

        db.session.remove()
        db.drop_all()
        self.context.pop()

    def login_admin(self):

        self.client.post(
            "/login",
            data={
                "email": "admin@test.com",
                "password": "Admin123456"
            }
        )

    def test_add_item_with_multiple_sizes(self):

        self.login_admin()

        response = self.client.post(
            "/admin/menu/add",
            data={
                "name": "new burger",
                "category": "Sandwiches",
                "pricing_type": "sizes",
                "small_price": "40",
                "medium_price": "60",
                "large_price": "90"
            }
        )

        self.assertEqual(response.status_code, 302)

        item = MenuItem.query.filter_by(
            name="new burger"
        ).first()

        self.assertIsNotNone(item)
        self.assertEqual(
            item.prices,
            {
                "small": 40.0,
                "medium": 60.0,
                "large": 90.0
            }
        )

    def test_add_item_without_name(self):

        self.login_admin()

        self.client.post(
            "/admin/menu/add",
            data={
                "name": "",
                "category": "Sandwiches",
                "pricing_type": "single",
                "price": "100"
            }
        )

        self.assertEqual(
            MenuItem.query.filter_by(name="").count(),
            0
        )

    def test_add_item_without_category(self):

        self.login_admin()

        self.client.post(
            "/admin/menu/add",
            data={
                "name": "new burger",
                "category": "",
                "pricing_type": "single",
                "price": "100"
            }
        )

        self.assertIsNone(
            MenuItem.query.filter_by(
                name="new burger"
            ).first()
        )

    def test_add_item_without_price(self):

        self.login_admin()

        self.client.post(
            "/admin/menu/add",
            data={
                "name": "new burger",
                "category": "Sandwiches",
                "pricing_type": "single",
                "price": ""
            }
        )

        self.assertIsNone(
            MenuItem.query.filter_by(
                name="new burger"
            ).first()
        )

    def test_add_item_with_invalid_size_prices(self):

        self.login_admin()

        self.client.post(
            "/admin/menu/add",
            data={
                "name": "new burger",
                "category": "Sandwiches",
                "pricing_type": "sizes",
                "small_price": "-10"
            }
        )

        self.assertIsNone(
            MenuItem.query.filter_by(
                name="new burger"
            ).first()
        )

    def test_update_item_with_missing_size_price(self):

        self.login_admin()

        self.client.post(
            "/admin/menu/update",
            data={
                "name": "burger",
                "price_small": "60",
                "price_medium": ""
            }
        )

        db.session.refresh(self.item)

        self.assertEqual(
            self.item.prices,
            {"small": 50, "medium": 80}
        )

    def test_update_item_with_invalid_price(self):

        self.login_admin()

        self.client.post(
            "/admin/menu/update",
            data={
                "name": "burger",
                "price_small": "-20",
                "price_medium": "90"
            }
        )

        db.session.refresh(self.item)

        self.assertEqual(
            self.item.prices,
            {"small": 50, "medium": 80}
        )

    def test_update_fixed_price_item(self):

        fixed = MenuItem(
            name="steak",
            category="Main Course",
            prices=300,
            available=True
        )

        db.session.add(fixed)
        db.session.commit()

        self.login_admin()

        self.client.post(
            "/admin/menu/update",
            data={
                "name": "steak",
                "price": "350"
            }
        )

        db.session.refresh(fixed)

        self.assertEqual(fixed.prices, 350.0)

    def test_change_nonexistent_item_availability(self):

        self.login_admin()

        response = self.client.post(
            "/admin/menu/availability",
            data={"name": "unknown"}
        )

        self.assertEqual(response.status_code, 302)

    def test_delete_nonexistent_item(self):

        self.login_admin()

        response = self.client.post(
            "/admin/menu/delete",
            data={"name": "unknown"}
        )

        self.assertEqual(response.status_code, 302)

    def test_seed_menu_updates_image(self):

        from web_app.menu_routes import seed_menu

        with patch(
            "web_app.menu_routes.find_menu_image",
            return_value="/static/images/burger.jpg"
        ):

            seed_menu()

        db.session.refresh(self.item)

        self.assertEqual(
            self.item.image,
            "/static/images/burger.jpg"
        )

    def test_seed_menu_does_not_commit_when_unchanged(self):

        from web_app.menu_routes import seed_menu

        with patch(
            "web_app.menu_routes.find_menu_image",
            return_value=None
        ):

            with patch.object(
                db.session,
                "commit",
                wraps=db.session.commit
            ) as commit_mock:

                seed_menu()

                commit_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()
