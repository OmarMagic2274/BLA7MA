
from flask import Blueprint, render_template
from flask_login import login_required, current_user

from web_app.models import Order


dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
@login_required
def index():

    orders = (
        Order.query
        .filter_by(user_id=current_user.id)
        .order_by(Order.created_at.desc(), Order.id.desc())
        .all()
    )

    recent_orders = orders[:5]

    total_orders = len(orders)

    total_spent = round(
        sum(order.total for order in orders),
        2
    )

    return render_template(
        "dashboard.html",
        user=current_user,
        orders=orders,
        recent_orders=recent_orders,
        total_orders=total_orders,
        total_spent=total_spent
    )
