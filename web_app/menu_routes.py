
from pathlib import Path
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


# ADMIN ACCESS
def admin_required(function):
    @wraps(function)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin:
            abort(403)
        return function(*args, **kwargs)

    return decorated_function


# IMAGE NAME NORMALIZATION
def normalize_name(name):
    return (
        name.lower()
        .replace(" ", "")
        .replace("_", "")
        .replace("-", "")
    )


# FIND MENU IMAGE
def find_menu_image(name):

    image_folder = (
        Path(__file__).resolve().parent
        / "static"
        / "images"
    )

    if not image_folder.exists():
        return None

    extensions = {".png", ".jpg", ".jpeg", ".webp"}

    target = normalize_name(name)

    for file in image_folder.iterdir():

        if file.suffix.lower() not in extensions:
            continue

        if normalize_name(file.stem) == target:
            return f"/static/images/{file.name}"

    return None


# SEED MENU AND FIX IMAGES
def seed_menu():

    changed = False

    # Create initial menu if database is empty
    if not MenuItem.query.first():

        for name, prices in MENU.items():

            item = MenuItem(
                name=name,
                category=CATEGORIES.get(name, "Other"),
                prices=prices.copy() if isinstance(prices, dict) else prices,
                available=True,
                image=find_menu_image(name)
            )

            db.session.add(item)

        db.session.flush()
        changed = True

    # Update images for existing menu items
    items = MenuItem.query.all()

    for item in items:

        correct_image = find_menu_image(item.name)

        if correct_image and item.image != correct_image:
            item.image = correct_image
            changed = True

    if changed:
        db.session.commit()


# GET PRICES FROM FORM
def get_prices_from_form():

    pricing_type = request.form.get("pricing_type", "single")

    if pricing_type == "sizes":

        prices = {}

        for size in ("small", "medium", "large"):

            value = request.form.get(
                f"{size}_price", ""
            ).strip()

            if value:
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


# DISPLAY MENU
@menu_bp.route("/menu")
def index():

    seed_menu()

    items = MenuItem.query.order_by(
        MenuItem.name
    ).all()

    return render_template(
        "menu/index.html",
        items=items
    )


# ADMIN MENU
@menu_bp.route("/admin/menu")
@admin_required
def admin_menu():

    seed_menu()

    items = MenuItem.query.order_by(
        MenuItem.name
    ).all()

    return render_template(
        "menu/admin.html",
        items=items
    )


# ADD MENU ITEM
@menu_bp.route("/admin/menu/add", methods=["POST"])
@admin_required
def add_menu():

    seed_menu()

    name = request.form.get(
        "name", ""
    ).strip().lower()

    category = request.form.get(
        "category", ""
    ).strip()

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
            image=find_menu_image(name)
        )

        db.session.add(item)
        db.session.commit()

        flash("Menu item added successfully.", "success")

    except (ValueError, TypeError) as error:

        db.session.rollback()

        flash(str(error), "error")

    return redirect(
        url_for("menu.admin_menu")
    )


# UPDATE MENU PRICE
@menu_bp.route("/admin/menu/update", methods=["POST"])
@admin_required
def update_menu():

    seed_menu()

    name = request.form.get(
        "name", ""
    ).strip().lower()

    item = MenuItem.query.filter_by(
        name=name
    ).first()

    if item is None:

        flash("Menu item not found.", "error")

        return redirect(url_for("menu.admin_menu"))

    try:

        if isinstance(item.prices, dict):

            prices = {}

            for size in item.prices:

                value = request.form.get(
                    f"price_{size}", ""
                ).strip()

                if not value:
                    raise ValueError(
                        f"Enter a price for {size}."
                    )

                prices[size] = float(value)

        else:

            value = request.form.get(
                "price", ""
            ).strip()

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

    return redirect(
        url_for("menu.admin_menu")
    )


# CHANGE AVAILABILITY
@menu_bp.route("/admin/menu/availability", methods=["POST"])
@admin_required
def change_menu_availability():

    name = request.form.get(
        "name", ""
    ).strip().lower()

    item = MenuItem.query.filter_by(
        name=name
    ).first()

    if item is None:

        flash("Menu item not found.", "error")

    else:

        item.available = not item.available

        db.session.commit()

        flash("Availability updated.", "success")

    return redirect(
        url_for("menu.admin_menu")
    )


# DELETE MENU ITEM
@menu_bp.route("/admin/menu/delete", methods=["POST"])
@admin_required
def delete_menu():

    name = request.form.get(
        "name", ""
    ).strip().lower()

    item = MenuItem.query.filter_by(
        name=name
    ).first()

    if item is None:

        flash("Menu item not found.", "error")

    else:

        db.session.delete(item)

        db.session.commit()

        flash("Menu item deleted.", "success")

    return redirect(
        url_for("menu.admin_menu")
    )
