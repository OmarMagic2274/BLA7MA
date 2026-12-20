# BLA7MA - Sequence Diagram

## Overview
This diagram illustrates the complete customer ordering process, including guest checkout and database storage.

```mermaid
sequenceDiagram
    actor Customer
    participant Flask as Flask Application
    participant Menu as Menu Database
    participant Session as Flask Session
    participant DB as SQLite Database

    Customer->>Flask: Open Menu
    Flask->>Menu: Retrieve Menu Items
    Menu-->>Flask: Return Menu Items
    Flask-->>Customer: Display Menu

    Customer->>Flask: Add Item to Cart
    Flask->>Menu: Validate Item and Availability
    Menu-->>Flask: Return Item Details
    Flask->>Session: Save Cart Item
    Session-->>Flask: Cart Updated
    Flask-->>Customer: Display Updated Cart

    Customer->>Flask: Proceed to Checkout
    Flask->>Session: Retrieve Cart
    Session-->>Flask: Return Cart Items

    Flask->>Flask: Calculate Subtotal, Tax and Total
    Flask->>DB: Create Order
    DB-->>Flask: Return Order ID

    Flask->>DB: Save Order Items
    DB-->>Flask: Confirm Saved Order

    Flask->>Session: Save Last Order ID
    Flask->>Session: Clear Shopping Cart

    Flask-->>Customer: Redirect to Confirmation
    Customer->>Flask: Open Order Confirmation
    Flask->>DB: Retrieve Order
    DB-->>Flask: Return Order Details
    Flask-->>Customer: Display Confirmation
```