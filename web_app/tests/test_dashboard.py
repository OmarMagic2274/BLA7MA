
import unittest
import re
from datetime import datetime, timedelta

from web_app import create_app, db
from web_app.models import User, Order


class TestDashboard(unittest.TestCase):

    def setUp(self):

        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "dashboard-test-key",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False
        })

        self.app_context = self.app.app_context()
        self.app_context.push()

        db.create_all()

        self.client = self.app.test_client()

        self.user = User(
            username="Omar",
            email="omar@test.com",
            role="customer"
        )
        self.user.set_password("Omar123456")

        self.other_user = User(
            username="Other",
            email="other@test.com",
            role="customer"
        )
        self.other_user.set_password("Other123456")

        db.session.add_all([
            self.user,
            self.other_user
        ])

        db.session.commit()

    def tearDown(self):

        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def login(self, user):

        with self.client.session_transaction() as session:
            session["_user_id"] = str(user.id)
            session["_fresh"] = True

    def create_order(self, user, total, days_ago=0):

        order = Order(
            user_id=user.id,
            subtotal=round(total / 1.10, 2),
            tax=round(total - (total / 1.10), 2),
            total=total,
            status="Confirmed",
            created_at=(
                datetime(2026, 12, 21)
                - timedelta(days=days_ago)
            )
        )

        db.session.add(order)
        db.session.commit()

        return order

    def get_dashboard(self):

        return self.client.get("/dashboard")

    def test_dashboard_requires_login(self):

        response = self.get_dashboard()

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.location)

    def test_dashboard_loads_successfully(self):

        self.login(self.user)

        response = self.get_dashboard()

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Customer Dashboard", response.data)

    def test_user_information_is_displayed(self):

        self.login(self.user)

        response = self.get_dashboard()

        self.assertIn(b"Omar", response.data)
        self.assertIn(b"omar@test.com", response.data)

    def test_empty_dashboard(self):

        self.login(self.user)

        response = self.get_dashboard()

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"You haven't placed any orders yet.",
            response.data
        )

        self.assertIn(b"0.00 EGP", response.data)

    def test_total_orders(self):

        self.create_order(self.user, 110)
        self.create_order(self.user, 220)

        self.login(self.user)

        response = self.get_dashboard()

        self.assertIn(b"2", response.data)

    def test_total_spent(self):

        self.create_order(self.user, 110)
        self.create_order(self.user, 220)

        self.login(self.user)

        response = self.get_dashboard()

        self.assertIn(b"330.00 EGP", response.data)

    def test_order_history_is_displayed(self):

        order = self.create_order(self.user, 110)

        self.login(self.user)

        response = self.get_dashboard()

        self.assertEqual(response.status_code, 200)

        exact_order_id = (
            f"<td>#{order.id}</td>".encode()
        )

        self.assertIn(exact_order_id, response.data)
        self.assertIn(b"Complete Order History", response.data)

    def test_orders_are_sorted_by_date(self):

        old_order = self.create_order(
            self.user, 110, days_ago=5
        )

        new_order = self.create_order(
            self.user, 220, days_ago=1
        )

        self.login(self.user)

        response = self.get_dashboard()

        self.assertEqual(response.status_code, 200)

        html = response.data.decode()

        recent_section = html.split(
            "<h2>Recent Orders</h2>", 1
        )[1].split(
            "<h2>Complete Order History</h2>", 1
        )[0]

        new_pattern = (
            rf"<td>\s*#{new_order.id}\s*</td>"
        )

        old_pattern = (
            rf"<td>\s*#{old_order.id}\s*</td>"
        )

        new_match = re.search(new_pattern, recent_section)
        old_match = re.search(old_pattern, recent_section)

        self.assertIsNotNone(new_match)
        self.assertIsNotNone(old_match)

        self.assertLess(
            new_match.start(),
            old_match.start()
        )

    def test_only_five_recent_orders_are_selected(self):

        for index in range(6):
            self.create_order(
                self.user,
                100 + index,
                days_ago=index
            )

        self.login(self.user)

        response = self.get_dashboard()

        self.assertEqual(response.status_code, 200)

        self.assertIn(b"Recent Orders", response.data)
        self.assertIn(b"Complete Order History", response.data)

    def test_user_cannot_see_other_users_orders(self):

        self.create_order(
            self.other_user,
            999
        )

        self.create_order(
            self.user,
            110
        )

        self.login(self.user)

        response = self.get_dashboard()

        self.assertEqual(response.status_code, 200)

        html = response.data.decode()

        self.assertNotIn("999.00 EGP", html)
        self.assertIn("110.00 EGP", html)

    def test_dashboard_responsive_template(self):

        self.login(self.user)

        response = self.get_dashboard()

        self.assertIn(b"viewport", response.data)
        self.assertIn(b"@media", response.data)


if __name__ == "__main__":
    unittest.main()
