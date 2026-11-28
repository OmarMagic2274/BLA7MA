
from menu import MENU, display_menu, get_item_price
from order import add_item, calculate_subtotal, display_order
from billing import print_receipt


def main():
    print("\nWelcome to BLA7MA Restaurant!")

    order = []

    display_menu()

    while True:
        choice = input(
            "\nEnter your order (or 'done' to finish): "
        ).lower().strip()

        if choice == "done":
            break

        if choice not in MENU:
            print("Dish not found!")
            continue

        if isinstance(MENU[choice], dict):
            size = input(
                "Choose size: "
            ).lower().strip()
        else:
            size = None

        try:
            price = get_item_price(choice, size)

            add_item(order, choice, size, price)

            print(f"{choice} added successfully!")

        except ValueError as error:
            print(error)

    if not order:
        print("\nNo items were ordered.")
        return

    display_order(order)

    subtotal = calculate_subtotal(order)

    print_receipt(order, subtotal)

    print("\nThank you for choosing BLA7MA!")


if __name__ == "__main__":
    main()
