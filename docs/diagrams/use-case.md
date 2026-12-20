# BLA7MA - Use Case Diagram

## 1. Overview

The Use Case Diagram describes how customers, guest users, and administrators interact with the BLA7MA Restaurant Ordering System.

## 2. Use Case Diagram

```mermaid
flowchart LR
    Customer([Registered Customer])
    Guest([Guest Customer])
    Admin([Administrator])

    subgraph System["BLA7MA Restaurant Ordering System"]
        Register([Create Account])
        Login([Login])
        Logout([Logout])
        Browse([Browse Menu])
        Cart([Manage Shopping Cart])
        Checkout([Checkout])
        Confirmation([View Order Confirmation])
        Dashboard([View Dashboard])
        History([View Order History])

        ManageMenu([Manage Menu Items])
        AddItem([Add Menu Item])
        UpdatePrice([Update Prices])
        Availability([Change Availability])
        DeleteItem([Delete Menu Item])

        ViewOrders([View All Orders])
        UpdateStatus([Update Order Status])
    end

    Guest --> Register
    Guest --> Browse
    Guest --> Cart
    Guest --> Checkout
    Guest --> Confirmation

    Customer --> Login
    Customer --> Logout
    Customer --> Browse
    Customer --> Cart
    Customer --> Checkout
    Customer --> Confirmation
    Customer --> Dashboard
    Customer --> History

    Admin --> Login
    Admin --> Logout
    Admin --> ManageMenu
    Admin --> ViewOrders
    Admin --> UpdateStatus

    ManageMenu --> AddItem
    ManageMenu --> UpdatePrice
    ManageMenu --> Availability
    ManageMenu --> DeleteItem
```

## 3. Customer Use Cases

- Create a new account.
- Log in and log out.
- Browse available menu items.
- Add items to the shopping cart.
- Update item quantities.
- Remove items from the cart.
- Complete checkout.
- View order confirmation.
- Access the customer dashboard.
- View personal order history.

## 4. Guest Customer Use Cases

- Browse the restaurant menu.
- Add items to the shopping cart.
- Update and remove cart items.
- Complete checkout without creating an account.
- View order confirmation.

## 5. Administrator Use Cases

- Log in as an administrator.
- Add new menu items.
- Update menu prices.
- Change item availability.
- Delete menu items.
- View all customer orders.
- Update order status.

## 6. Access Control

- Customers can access customer features.
- Guests can place orders without authentication.
- Only authenticated administrators can access administrative functions.
- Customers cannot access administrator-only pages.
```