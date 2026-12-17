
import unittest

from web_app import create_app, db
from web_app.models import User


class AuthenticationTests(unittest.TestCase):

    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-secret-key",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
        })

        self.client = self.app.test_client()

        self.app_context = self.app.app_context()
        self.app_context.push()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def register_user(
        self,
        username="Omar",
        email="omar@test.com",
        password="Omar123456",
        confirm_password="Omar123456"
    ):
        return self.client.post(
            "/register",
            data={
                "username": username,
                "email": email,
                "password": password,
                "confirm_password": confirm_password
            },
            follow_redirects=True
        )

    def login_user(self, email="omar@test.com", password="Omar123456"):
        return self.client.post(
            "/login",
            data={
                "email": email,
                "password": password
            },
            follow_redirects=True
        )

    def test_register_success(self):
        response = self.register_user()

        self.assertEqual(response.status_code, 200)

        user = User.query.filter_by(email="omar@test.com").first()

        self.assertIsNotNone(user)
        self.assertNotEqual(user.password_hash, "Omar123456")
        self.assertTrue(user.check_password("Omar123456"))

    def test_duplicate_email(self):
        self.register_user()

        response = self.register_user(
            username="AnotherUser"
        )

        self.assertIn(
            b"Email already exists.",
            response.data
        )

    def test_duplicate_username(self):
        self.register_user()

        response = self.register_user(
            email="another@test.com"
        )

        self.assertIn(
            b"Username already exists.",
            response.data
        )

    def test_short_password(self):
        response = self.register_user(
            password="123",
            confirm_password="123"
        )

        self.assertIn(
            b"Password must be at least 8 characters.",
            response.data
        )

        self.assertEqual(User.query.count(), 0)

    def test_password_mismatch(self):
        response = self.register_user(
            confirm_password="Different123"
        )

        self.assertIn(
            b"Passwords do not match.",
            response.data
        )

        self.assertEqual(User.query.count(), 0)

    def test_login_success(self):
        self.register_user()

        response = self.login_user()

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome back!", response.data)

    def test_login_wrong_password(self):
        self.register_user()

        response = self.login_user(password="WrongPassword")

        self.assertIn(
            b"Invalid email or password.",
            response.data
        )

    def test_dashboard_requires_login(self):
        response = self.client.get("/dashboard")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.location)

    def test_logout(self):
        self.register_user()
        self.login_user()

        response = self.client.post(
            "/logout",
            follow_redirects=True
        )

        self.assertIn(
            b"You have been logged out.",
            response.data
        )


if __name__ == "__main__":
    unittest.main()
