
import math
from menu import MENU

CATEGORIES = {
    "rice": "Meals",
    "pasta": "Meals",
    "beef burger": "Sandwiches",
    "chicken burger": "Sandwiches",
    "steak": "Main Dishes",
    "salad": "Appetizers",
    "french fries": "Appetizers",
    "pepperoni pizza": "Pizza",
    "mix pizza": "Pizza",
    "sausage pizza": "Pizza",
    "orange juice": "Drinks",
    "lemonade": "Drinks",
    "v cola": "Drinks",
    "spiro spathis": "Drinks"
}


def validate_prices(prices):
    values = list(prices.values()) if isinstance(prices, dict) else [prices]

    if not values:
        raise ValueError("Prices are required")

    for price in values:

        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise ValueError("Prices must be numbers")

        if not math.isfinite(price):
            raise ValueError("Prices must be finite numbers")

        if price <= 0:
            raise ValueError("Prices must be positive")


def initialize_menu():
    items = []

    for name, price in MENU.items():
        items.append({
            "name": name,
            "category": CATEGORIES.get(name, "Other"),
            "prices": price.copy() if isinstance(price, dict) else price,
            "available": True,
            "image": "/static/images/" + name.replace(" ", "_") + ".png"
        })

    return items


def find_item(items, name):
    for item in items:
        if item["name"].lower() == name.strip().lower():
            return item

    return None


def add_menu_item(items, name, category, prices):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Item name is required")

    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category is required")

    name = name.strip().lower()

    if find_item(items, name):
        raise ValueError("Item already exists")

    validate_prices(prices)

    items.append({
        "name": name,
        "category": category.strip(),
        "prices": prices.copy() if isinstance(prices, dict) else prices,
        "available": True,
        "image": "/static/images/" + name.replace(" ", "_") + ".png"
    })


def update_price(items, name, prices):
    item = find_item(items, name)

    if item is None:
        raise ValueError("Item not found")

    validate_prices(prices)

    item["prices"] = prices.copy() if isinstance(prices, dict) else prices


def delete_menu_item(items, name):
    item = find_item(items, name)

    if item is None:
        raise ValueError("Item not found")

    items.remove(item)


def change_availability(items, name):
    item = find_item(items, name)

    if item is None:
        raise ValueError("Item not found")

    item["available"] = not item["available"]
