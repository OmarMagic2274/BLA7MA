



from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from flask_login import current_user, login_required

from web_app import db
from web_app.models import MenuItem, Order, OrderItem

from cart import (
    add_item,
    remove_item,
    update_quantity,
    calculate_totals
)


cart_bp = Blueprint("cart", __name__)


# =========================
# HOME - LOGIN FIRST
# =========================

@cart_bp.route("/")
def home():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    return redirect(url_for("auth.login"))


# =========================
# VIEW CART
# =========================

@cart_bp.route("/cart")
@login_required
def view_cart():

    cart = session.get("cart", [])
    totals = calculate_totals(cart)

    return render_template(
        "cart.html",
        cart=cart,
        totals=totals
    )


# =========================
# ADD ITEM TO CART
# =========================

@cart_bp.route("/cart/add", methods=["POST"])
@login_required
def add_to_cart():

    name = request.form.get(
        "item", ""
    ).strip().lower()

    size = request.form.get("size") or None

    product = MenuItem.query.filter_by(
        name=name
    ).first()

    if product is None:
        flash("Item not found.", "error")
        return redirect(url_for("menu.index"))

    if not product.available:
        flash("This item is unavailable.", "error")
        return redirect(url_for("menu.index"))

    prices = product.prices

    if isinstance(prices, dict):

        if size not in prices:
            flash("Please select a valid size.", "error")
            return redirect(url_for("menu.index"))

        price = prices[size]

    else:

        size = None
        price = prices

    cart = session.get("cart", [])

    add_item(cart, name, size, price)

    session["cart"] = cart
    session.modified = True

    flash(
        f"{product.name} added to your cart!",
        "success"
    )

    # Return to menu to continue shopping
    return redirect(url_for("menu.index"))


# =========================
# UPDATE QUANTITY
# =========================

@cart_bp.route("/cart/update", methods=["POST"])
@login_required
def update_cart():

    name = request.form.get(
        "item", ""
    ).strip().lower()

    size = request.form.get("size") or None

    try:

        quantity = int(
            request.form.get("quantity", 1)
        )

        cart = session.get("cart", [])

        update_quantity(
            cart,
            name,
            size,
            quantity
        )

        session["cart"] = cart
        session.modified = True

        flash("Quantity updated.", "success")

    except (ValueError, TypeError):
        flash("Invalid quantity.", "error")

    return redirect(url_for("cart.view_cart"))


# =========================
# REMOVE ITEM
# =========================

@cart_bp.route("/cart/remove", methods=["POST"])
@login_required
def remove_from_cart():

    name = request.form.get(
        "item", ""
    ).strip().lower()

    size = request.form.get("size") or None

    cart = session.get("cart", [])

    try:

        remove_item(
            cart,
            name,
            size
        )

        session["cart"] = cart
        session.modified = True

        flash("Item removed.", "success")

    except ValueError:
        flash("Item not found.", "error")

    return redirect(url_for("cart.view_cart"))


# =========================
# CHECKOUT - ONE COMPLETE ORDER
# =========================

@cart_bp.route("/checkout", methods=["POST"])
@login_required
def checkout():

    cart = session.get("cart", [])

    if not cart:
        flash("Your cart is empty.", "error")
        return redirect(url_for("cart.view_cart"))

    totals = calculate_totals(cart)

    try:

        # Create one order for all cart items
        order = Order(
            user_id=current_user.id,
            subtotal=totals["subtotal"],
            tax=totals["tax"],
            total=totals["total"],
            status="Confirmed"
        )

        db.session.add(order)
        db.session.flush()

        # Add every cart item to the same order
        for item in cart:

            order_item = OrderItem(
                order_id=order.id,
                item_name=item["item"],
                size=item.get("size"),
                unit_price=item["unit_price"],
                quantity=item["quantity"]
            )

            db.session.add(order_item)

        db.session.commit()

        session["last_order_id"] = order.id

        session["last_order"] = {
            "items": [
                item.copy() for item in cart
            ],
            "subtotal": totals["subtotal"],
            "tax": totals["tax"],
            "total": totals["total"]
        }

        # Empty cart after successful checkout
        session["cart"] = []
        session.modified = True

        flash(
            "Your complete order was placed successfully!",
            "success"
        )

        return redirect(
            url_for("cart.order_confirmation")
        )

    except Exception:

        db.session.rollback()

        flash(
            "Could not complete your order.",
            "error"
        )

        return redirect(
            url_for("cart.view_cart")
        )


# =========================
# ORDER CONFIRMATION
# =========================

@cart_bp.route("/order-confirmation")
@login_required
def order_confirmation():

    order_id = session.get("last_order_id")

    if not order_id:
        flash("No recent order found.", "error")
        return redirect(url_for("cart.view_cart"))

    order = db.session.get(Order, order_id)

    if order is None or order.user_id != current_user.id:

        flash("Order not found.", "error")

        return redirect(
            url_for("cart.view_cart")
        )

    return render_template(
        "confirmation.html",
        order=order
    )
