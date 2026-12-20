
from functools import wraps

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, abort
)
from flask_login import login_required, current_user

from web_app import db
from web_app.models import MenuItem
from menu import MENU
from menu_service import CATEGORIES, validate_prices


menu_bp = Blueprint("menu", __name__)


def admin_required(function):
    @wraps(function)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin:
            abort(403)
        return function(*args, **kwargs)

    return decorated_function


def seed_menu():
    """Import the original menu into the database once."""
    if MenuItem.query.first():
        return

    for name, prices in MENU.items():
        image_name = name.replace(" ", "_") + ".png"

        item = MenuItem(
            name=name,
            category=CATEGORIES.get(name, "Other"),
            prices=prices.copy() if isinstance(prices, dict) else prices,
            available=True,
            image=f"/static/images/{image_name}"
        )

        db.session.add(item)

    db.session.commit()


def get_prices_from_form():
    pricing_type = request.form.get("pricing_type", "single")

    if pricing_type == "sizes":
        prices = {}

        for size in ("small", "medium", "large"):
            value = request.form.get(f"{size}_price", "").strip()

            if not value:
                continue

            prices[size] = float(value)

        if not prices:
            raise ValueError("Enter at least one size price.")

    else:
        value = request.form.get("price", "").strip()

        if not value:
            raise ValueError("Price is required.")

        prices = float(value)

    validate_prices(prices)
    return prices


@menu_bp.route("/menu")
def index():
    seed_menu()

    items = MenuItem.query.order_by(MenuItem.name).all()

    return render_template(
        "menu/index.html",
        items=items
    )


@menu_bp.route("/admin/menu")
@admin_required
def admin_menu():
    seed_menu()

    items = MenuItem.query.order_by(MenuItem.name).all()

    return render_template(
        "menu/admin.html",
        items=items
    )


@menu_bp.route("/admin/menu/add", methods=["POST"])
@admin_required
def add_menu():
    seed_menu()

    name = request.form.get("name", "").strip().lower()
    category = request.form.get("category", "").strip()

    try:
        if not name or not category:
            raise ValueError("Name and category are required.")

        if MenuItem.query.filter_by(name=name).first():
            raise ValueError("This item already exists.")

        prices = get_prices_from_form()

        item = MenuItem(
            name=name,
            category=category,
            prices=prices,
            available=True,
            image=f"/static/images/{name.replace(' ', '_')}.png"
        )

        db.session.add(item)
        db.session.commit()

        flash("Menu item added successfully.", "success")

    except (ValueError, TypeError) as error:
        db.session.rollback()
        flash(str(error), "error")

    return redirect(url_for("menu.admin_menu"))


@menu_bp.route("/admin/menu/update", methods=["POST"])
@admin_required
def update_menu():
    seed_menu()

    name = request.form.get("name", "").strip().lower()
    item = MenuItem.query.filter_by(name=name).first()

    if item is None:
        flash("Menu item not found.", "error")
        return redirect(url_for("menu.admin_menu"))

    try:
        if isinstance(item.prices, dict):
            prices = {}

            for size in item.prices:
                value = request.form.get(f"price_{size}", "").strip()

                if not value:
                    raise ValueError(f"Enter a price for {size}.")

                prices[size] = float(value)

        else:
            value = request.form.get("price", "").strip()

            if not value:
                raise ValueError("Price is required.")

            prices = float(value)

        validate_prices(prices)

        item.prices = prices
        db.session.commit()

        flash("Prices updated successfully.", "success")

    except (ValueError, TypeError) as error:
        db.session.rollback()
        flash(str(error), "error")

    return redirect(url_for("menu.admin_menu"))


@menu_bp.route("/admin/menu/availability", methods=["POST"])
@admin_required
def change_menu_availability():
    name = request.form.get("name", "").strip().lower()
    item = MenuItem.query.filter_by(name=name).first()

    if item is None:
        flash("Menu item not found.", "error")
    else:
        item.available = not item.available
        db.session.commit()
        flash("Availability updated.", "success")

    return redirect(url_for("menu.admin_menu"))


@menu_bp.route("/admin/menu/delete", methods=["POST"])
@admin_required
def delete_menu():
    name = request.form.get("name", "").strip().lower()
    item = MenuItem.query.filter_by(name=name).first()

    if item is None:
        flash("Menu item not found.", "error")
    else:
        db.session.delete(item)
        db.session.commit()
        flash("Menu item deleted.", "success")

    return redirect(url_for("menu.admin_menu"))
