
def add_item(order, item, size, price):
    order.append({
        "item": item,
        "size": size,
        "price": price
    })


def calculate_subtotal(order):
    subtotal = 0

    for item in order:
        subtotal += item["price"]

    return subtotal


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
