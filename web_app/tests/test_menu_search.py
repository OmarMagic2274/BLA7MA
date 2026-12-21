
import unittest

from web_app import create_app, db
from web_app.models import MenuItem


class TestMenuSearchAndFiltering(unittest.TestCase):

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

        items = [
            MenuItem(
                name="chicken burger",
                category="Sandwiches",
                prices=100,
                available=True
            ),
            MenuItem(
                name="beef burger",
                category="Sandwiches",
                prices=150,
                available=True
            ),
            MenuItem(
                name="chocolate cake",
                category="Desserts",
                prices=80,
                available=False
            )
        ]

        db.session.add_all(items)
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def get_menu(self):
        return self.client.get("/menu")

    # SEARCH INTERFACE TESTS

    def test_search_input_exists(self):
        response = self.get_menu()

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b'id="searchInput"',
            response.data
        )

    def test_category_filter_exists(self):
        response = self.get_menu()

        self.assertIn(
            b'id="categoryFilter"',
            response.data
        )

        self.assertIn(
            b"Sandwiches",
            response.data
        )

        self.assertIn(
            b"Desserts",
            response.data
        )

    # SEARCH FUNCTION TESTS

    def test_menu_items_have_search_names(self):
        response = self.get_menu()

        self.assertIn(
            b'data-name="chicken burger"',
            response.data
        )

        self.assertIn(
            b'data-name="beef burger"',
            response.data
        )

    def test_case_insensitive_search(self):
        response = self.get_menu()

        self.assertIn(
            b".toLowerCase()",
            response.data
        )

    def test_search_uses_partial_matching(self):
        response = self.get_menu()

        self.assertIn(
            b".includes(searchValue)",
            response.data
        )

    # CATEGORY FILTER TESTS

    def test_category_data_is_available(self):
        response = self.get_menu()

        self.assertIn(
            b'data-category="sandwiches"',
            response.data
        )

        self.assertIn(
            b'data-category="desserts"',
            response.data
        )

    def test_category_filter_logic_exists(self):
        response = self.get_menu()

        self.assertIn(
            b"category === selectedCategory",
            response.data
        )

    # EMPTY RESULTS TEST

    def test_no_results_message_exists(self):
        response = self.get_menu()

        self.assertIn(
            b'id="noResults"',
            response.data
        )

        self.assertIn(
            b"No meals found",
            response.data
        )

    def test_no_results_visibility_logic_exists(self):
        response = self.get_menu()

        self.assertIn(
            b"visibleCount === 0",
            response.data
        )

    # AVAILABILITY FILTER TEST

    def test_availability_filter_exists(self):
        response = self.get_menu()

        self.assertIn(
            b'id="availabilityFilter"',
            response.data
        )

        self.assertIn(
            b'data-available="available"',
            response.data
        )

        self.assertIn(
            b'data-available="unavailable"',
            response.data
        )


if __name__ == "__main__":
    unittest.main()
