
import math

TAX_RATE = 0.10


def add_item(cart, item, size, unit_price, quantity=1):

    if not isinstance(item, str) or not item.strip():
        raise ValueError("Invalid item name")

    if (
        isinstance(unit_price, bool)
        or not isinstance(unit_price, (int, float))
        or not math.isfinite(unit_price)
        or unit_price <= 0
    ):
        raise ValueError("Invalid item price")

    if (
        not isinstance(quantity, int)
        or isinstance(quantity, bool)
        or quantity <= 0
    ):
        raise ValueError("Quantity must be a positive integer")

    for cart_item in cart:
        if cart_item["item"] == item and cart_item["size"] == size:
            cart_item["quantity"] += quantity
            return cart

    cart.append({
        "item": item,
        "size": size,
        "unit_price": unit_price,
        "quantity": quantity
    })

    return cart


def remove_item(cart, item, size=None):

    for index, cart_item in enumerate(cart):
        if cart_item["item"] == item and cart_item["size"] == size:
            cart.pop(index)
            return cart

    raise ValueError("Item not found in cart")


def update_quantity(cart, item, size, quantity):

    if (
        not isinstance(quantity, int)
        or isinstance(quantity, bool)
        or quantity <= 0
    ):
        raise ValueError("Quantity must be a positive integer")

    for cart_item in cart:
        if cart_item["item"] == item and cart_item["size"] == size:
            cart_item["quantity"] = quantity
            return cart

    raise ValueError("Item not found in cart")


def calculate_subtotal(cart):

    return sum(
        item["unit_price"] * item["quantity"]
        for item in cart
    )


def calculate_totals(cart):

    subtotal = calculate_subtotal(cart)
    tax = round(subtotal * TAX_RATE, 2)
    total = round(subtotal + tax, 2)

    return {
        "subtotal": subtotal,
        "tax": tax,
        "total": total
    }
