
TAX_RATE = 0.10


def calculate_tax(subtotal):
    return subtotal * TAX_RATE


def calculate_total(subtotal):
    tax = calculate_tax(subtotal)
    return subtotal + tax


def print_receipt(order, subtotal):
    tax = calculate_tax(subtotal)
    total = calculate_total(subtotal)

    print("\n========== RECEIPT ==========")

    for item in order:
        if item["size"] is None:
            print(f'{item["item"]}: {item["price"]} EGP')
        else:
            print(
                f'{item["item"]} ({item["size"]}): '
                f'{item["price"]} EGP'
            )

    print("-----------------------------")
    print(f"Subtotal: {subtotal:.2f} EGP")
    print(f"Tax (10%): {tax:.2f} EGP")
    print(f"Total: {total:.2f} EGP")
    print("=============================")
