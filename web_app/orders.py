from functools import wraps

from flask import Blueprint, render_template, request
from flask import redirect, url_for, flash, abort

from flask_login import login_required, current_user

from web_app import db
from web_app.models import Order


orders_bp = Blueprint("orders", __name__)


def admin_required(func):
    @wraps(func)
    @login_required
    def wrapper(*args, **kwargs):
        if not current_user.is_admin:
            abort(403)

        return func(*args, **kwargs)

    return wrapper


@orders_bp.route("/admin/orders")
@admin_required
def admin_orders():

    orders = Order.query.order_by(
        Order.created_at.desc()
    ).all()

    return render_template(
        "admin_orders.html",
        orders=orders
    )


@orders_bp.route("/admin/orders/update", methods=["POST"])
@admin_required
def update_order_status():

    order_id = request.form.get("order_id")
    status = request.form.get("status")

    allowed = [
        "Confirmed",
        "Preparing",
        "Ready",
        "Delivered",
        "Cancelled"
    ]

    order = db.session.get(Order, order_id)

    if not order:
        abort(404)

    if status not in allowed:
        flash("Invalid order status.", "error")
        return redirect(url_for("orders.admin_orders"))

    order.status = status
    db.session.commit()

    flash("Order updated successfully.", "success")

    return redirect(url_for("orders.admin_orders"))