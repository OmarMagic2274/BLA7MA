from flask import Flask, render_template, request, redirect, flash

from menu_service import (
    initialize_menu,
    add_menu_item,
    update_price,
    delete_menu_item,
    change_availability
)

app = Flask(__name__)
app.secret_key = "local-preview-only"

items = initialize_menu()


@app.route("/")
@app.route("/menu")
def menu_page():
    return render_template("menu/index.html", items=items)


@app.route("/admin/menu")
def admin_menu():
    return render_template("menu/admin.html", items=items)


@app.route("/admin/menu/add", methods=["POST"])
def add_item():
    try:
        name = request.form["name"]
        category = request.form["category"]
        pricing_type = request.form["pricing_type"]

        if pricing_type == "single":
            prices = float(request.form["price"])

        elif pricing_type == "sizes":
            prices = {
                "small": float(request.form["small_price"]),
                "medium": float(request.form["medium_price"]),
                "large": float(request.form["large_price"])
            }

        else:
            raise ValueError("Invalid pricing type")

        add_menu_item(
            items,
            name,
            category,
            prices
        )

        flash("Item added successfully.")

    except (ValueError, KeyError) as e:
        flash(str(e) or "Invalid input.")

    return redirect("/admin/menu")

    try:
        add_menu_item(
            items,
            request.form["name"],
            request.form["category"],
            float(request.form["price"])
        )
        flash("Item added successfully.")
    except ValueError as e:
        flash(str(e))

    return redirect("/admin/menu")


@app.route("/admin/menu/update", methods=["POST"])
def update_item():
    try:
        if "price" in request.form:
            prices = float(request.form["price"])
        else:
            prices = {
                key[6:]: float(value)
                for key, value in request.form.items()
                if key.startswith("price_")
            }

        update_price(items, request.form["name"], prices)
        flash("Price updated successfully.")
    except ValueError as e:
        flash(str(e))

    return redirect("/admin/menu")


@app.route("/admin/menu/delete", methods=["POST"])
def delete_item():
    try:
        delete_menu_item(items, request.form["name"])
        flash("Item deleted successfully.")
    except ValueError as e:
        flash(str(e))

    return redirect("/admin/menu")


@app.route("/admin/menu/availability", methods=["POST"])
def availability():
    try:
        change_availability(items, request.form["name"])
        flash("Availability updated successfully.")
    except ValueError as e:
        flash(str(e))

    return redirect("/admin/menu")


if __name__ == "__main__":
    app.run(debug=True, port=5000)