from contextlib import contextmanager
import sqlite3
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone


# Existing order functions - preserved

def add_item(order, item, size, price):
    if not isinstance(price, (int, float)) or price <= 0:
        raise ValueError("Invalid price")

    order.append({
        "item": item,
        "size": size,
        "price": price
    })


def calculate_subtotal(order):
    return sum(item["price"] for item in order)


def display_order(order):
    print("\n========== YOUR ORDER ==========")

    for item in order:
        if item["size"] is None:
            print(f'{item["item"]}: {item["price"]} EGP')
        else:
            print(
                f'{item["item"]} ({item["size"]}): '
                f'{item["price"]} EGP'
            )

    print("================================")


# Order Management

DEFAULT_DB = Path("instance") / "orders.db"

ORDER_STATUSES = (
    "placed",
    "confirmed",
    "preparing",
    "ready",
    "completed",
    "cancelled"
)



@contextmanager
def get_connection(db_path=None):
    path = Path(db_path) if db_path else DEFAULT_DB

    path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()



def initialize_order_db(db_path=None):
    with get_connection(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id TEXT PRIMARY KEY,
                customer_id INTEGER,
                items TEXT NOT NULL,
                subtotal REAL NOT NULL,
                tax REAL NOT NULL,
                total REAL NOT NULL,
                status TEXT NOT NULL DEFAULT 'placed',
                created_at TEXT NOT NULL
            )
        """)


def create_order(items, subtotal, tax, total,
                 customer_id=None, db_path=None):

    if not isinstance(items, list) or not items:
        raise ValueError("Order must contain items")

    if any(
        not isinstance(value, (int, float))
        or isinstance(value, bool)
        or value < 0
        for value in (subtotal, tax, total)
    ):
        raise ValueError("Invalid order totals")

    order_id = uuid.uuid4().hex[:12].upper()

    order_data = {
        "id": order_id,
        "customer_id": customer_id,
        "items": items,
        "subtotal": round(subtotal, 2),
        "tax": round(tax, 2),
        "total": round(total, 2),
        "status": "placed",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    initialize_order_db(db_path)

    with get_connection(db_path) as connection:
        connection.execute("""
            INSERT INTO orders (
                id, customer_id, items,
                subtotal, tax, total,
                status, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            order_data["id"],
            order_data["customer_id"],
            json.dumps(order_data["items"]),
            order_data["subtotal"],
            order_data["tax"],
            order_data["total"],
            order_data["status"],
            order_data["created_at"]
        ))

    return order_data


def get_order(order_id, db_path=None):
    initialize_order_db(db_path)

    with get_connection(db_path) as connection:
        row = connection.execute(
            "SELECT * FROM orders WHERE id = ?",
            (order_id,)
        ).fetchone()

    if row is None:
        return None

    result = dict(row)
    result["items"] = json.loads(result["items"])

    return result


def get_order_history(customer_id=None, db_path=None):
    initialize_order_db(db_path)

    with get_connection(db_path) as connection:
        if customer_id is None:
            rows = connection.execute(
                "SELECT * FROM orders ORDER BY created_at DESC"
            ).fetchall()
        else:
            rows = connection.execute(
                """SELECT * FROM orders
                   WHERE customer_id = ?
                   ORDER BY created_at DESC""",
                (customer_id,)
            ).fetchall()

    results = []

    for row in rows:
        order = dict(row)
        order["items"] = json.loads(order["items"])
        results.append(order)

    return results


def update_order_status(order_id, new_status, db_path=None):
    if new_status not in ORDER_STATUSES:
        raise ValueError("Invalid order status")

    initialize_order_db(db_path)

    with get_connection(db_path) as connection:
        cursor = connection.execute(
            "UPDATE orders SET status = ? WHERE id = ?",
            (new_status, order_id)
        )

        if cursor.rowcount == 0:
            raise ValueError("Order not found")

    return get_order(order_id, db_path)
