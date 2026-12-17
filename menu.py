MENU = {
    "rice": {"small": 25, "medium": 40, "large": 60},

    "pasta": {"small": 30, "medium": 50, "large": 70},

    "beef burger": {"small": 50, "medium": 80, "large": 120},

    "chicken burger": {"small": 40, "medium": 60, "large": 90},

    "steak": 300,

    "salad": {"small": 29, "large": 49},

    "french fries": 49,

    "pepperoni pizza": {"small": 85, "medium": 120, "large": 160},

    "mix pizza": {"small": 90, "medium": 130, "large": 180},

    "sausage pizza": {"small": 129, "medium": 149, "large": 179},

    "orange juice": 35,

    "lemonade": 30,

    "v cola": 20,

    "spiro spathis": 18
}

menu = MENU

def display_menu():
    print("\n========== BLA7MA MENU ==========")

    for item, prices in MENU.items():
        if isinstance(prices, dict):
            print(f"\n{item.title()}:")
            for size, price in prices.items():
                print(f"  {size.title()}: {price} EGP")
        else:
            print(f"{item.title()}: {prices} EGP")

    print("\n=================================")


def get_item_price(item, size=None):
    if item not in MENU:
        raise ValueError("Item not found!")

    prices = MENU[item]

    if isinstance(prices, dict):
        if size not in prices:
            raise ValueError("Invalid size!")
        return prices[size]

    return prices