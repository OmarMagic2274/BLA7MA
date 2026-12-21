from order import create_order, get_order
from flask import Flask, render_template, request, redirect, url_for, session, flash

from menu import menu as MENU
from cart import add_item, remove_item, update_quantity, calculate_totals

app = Flask(__name__)

app.config["SECRET_KEY"] = "development-secret-key"


@app.route("/")
def home():
    return redirect(url_for("view_cart"))


@app.route("/cart")
def view_cart():
    cart = session.get("cart", [])
    totals = calculate_totals(cart)

    return render_template(
        "cart.html",
        menu=MENU,
        cart=cart,
        totals=totals
    )


@app.route("/cart/add", methods=["POST"])
def add_to_cart():
    item = request.form.get("item", "").strip().lower()
    size = request.form.get("size") or None

    if item not in MENU:
        flash("Invalid menu item.")
        return redirect(url_for("view_cart"))

    price_data = MENU[item]

    if isinstance(price_data, dict):
        if size not in price_data:
            flash("Please select a valid size.")
            return redirect(url_for("view_cart"))
        price = price_data[size]
    else:
        size = None
        price = price_data

    cart = session.get("cart", [])
    add_item(cart, item, size, price)
    session["cart"] = cart
    session.modified = True

    return redirect(url_for("view_cart"))


@app.route("/cart/update", methods=["POST"])
def update_cart():
    item = request.form.get("item")
    size = request.form.get("size") or None

    try:
        quantity = int(request.form.get("quantity", 1))
        cart = session.get("cart", [])
        update_quantity(cart, item, size, quantity)
        session["cart"] = cart
        session.modified = True
    except (ValueError, TypeError):
        flash("Invalid quantity or item.")

    return redirect(url_for("view_cart"))


@app.route("/cart/remove", methods=["POST"])
def remove_from_cart():
    item = request.form.get("item")
    size = request.form.get("size") or None

    cart = session.get("cart", [])

    try:
        remove_item(cart, item, size)
        session["cart"] = cart
        session.modified = True
    except ValueError:
        flash("Item not found.")

    return redirect(url_for("view_cart"))


@app.route("/checkout", methods=["POST"])
def checkout():
    cart = session.get("cart", [])

    if not cart:
        flash("Your cart is empty.")
        return redirect(url_for("view_cart"))

    totals = calculate_totals(cart)

    try:
        # Save the order permanently in SQLite
        saved_order = create_order(
            items=cart.copy(),
            subtotal=totals["subtotal"],
            tax=totals["tax"],
            total=totals["total"]
        )

        # Keep the saved order for confirmation page
        session["last_order"] = saved_order

        order_ids = session.get("order_ids", [])

        if saved_order["id"] not in order_ids:
            order_ids.append(saved_order["id"])

        session["order_ids"] = order_ids

        # Clear the shopping cart after successful saving
        session["cart"] = []
        session.modified = True

        return redirect(url_for("order_confirmation"))

    except Exception:
        app.logger.exception("Failed to save order")
        flash("Could not place your order. Please try again.")
        return redirect(url_for("view_cart"))


@app.route("/order-confirmation")
def order_confirmation():
    order = session.get("last_order")

    if not order:
        return redirect(url_for("view_cart"))

    return render_template("confirmation.html", order=order)
@app.route("/order-history")
def order_history():

    order_ids = session.get("order_ids", [])
    orders = []

    for order_id in reversed(order_ids):
        order = get_order(order_id)

        if order:
            orders.append(order)

    return render_template(
        "order_history.html",
        orders=orders
    )

if __name__ == "__main__":
    app.run(debug=True)
