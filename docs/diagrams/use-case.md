
# BLA7MA - Use Case Diagram

## 1. Overview

The Use Case Diagram describes how visitors, registered customers, and administrators interact with the BLA7MA Restaurant Ordering System.

It represents the main functionalities implemented in the Flask application, including authentication, menu browsing, shopping cart management, checkout, and administrative operations.

## 2. Use Case Diagram

```mermaid
flowchart LR
    Visitor([Visitor])
    Customer([Registered Customer])
    Admin([Administrator])

    subgraph System["BLA7MA Restaurant Ordering System"]
        Register([Create Account])
        Login([Login])
        Logout([Logout])

        Browse([Browse Menu])
        Cart([View Shopping Cart])
        Add([Add Items to Cart])
        Update([Update Item Quantity])
        Remove([Remove Cart Items])

        Checkout([Checkout])
        Calculate([Calculate Subtotal, Tax and Total])
        Confirmation([View Order Confirmation])

        Dashboard([View Dashboard])
        History([View Order History])

        ManageMenu([Manage Menu Items])
        AddItem([Add Menu Item])
        UpdatePrice([Update Menu Prices])
        Availability([Change Item Availability])
        DeleteItem([Delete Menu Item])

        ViewOrders([View Customer Orders])
        UpdateStatus([Update Order Status])
    end

    Visitor --> Register
    Visitor --> Login

    Customer --> Login
    Customer --> Logout
    Customer --> Browse
    Customer --> Cart
    Customer --> Add
    Customer --> Update
    Customer --> Remove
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

    Checkout --> Calculate
```

## 3. Visitor Use Cases

- Create a new customer account.
- Log in to an existing account.

## 4. Registered Customer Use Cases

- Log in and log out.
- Browse restaurant menu items.
- View food names, prices, categories, and images.
- Add multiple items to the shopping cart.
- Update item quantities.
- Remove items from the cart.
- View cart subtotal, tax, and total.
- Complete checkout.
- View order confirmation.
- Access the customer dashboard.
- View personal order history.

## 5. Administrator Use Cases

- Log in as an administrator.
- Add new menu items.
- Update menu item prices.
- Change item availability.
- Delete menu items.
- View customer orders.
- Update order statuses.

## 6. Access Control

- Authentication is handled using Flask-Login.
- Protected customer operations require authentication.
- Shopping cart and checkout routes require an authenticated user.
- Administrative operations require administrator authorization.
- Customers cannot access administrator-only operations.
- CSRF protection is enabled for form submissions.

## 7. Summary

The Use Case Diagram represents the main interactions between system users and the implemented application functionalities.

The system separates customer operations from administrative operations and protects restricted functionality through authentication and authorization.
