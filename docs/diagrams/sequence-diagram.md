
# BLA7MA - Sequence Diagrams

## 1. Overview

The Sequence Diagrams illustrate the interactions between customers, the Flask application, application sessions, SQLAlchemy models, and the configured database.

The diagrams represent the main application workflows, including authentication, adding items to the shopping cart, checkout, and order confirmation.

## 2. User Authentication Sequence

```mermaid
sequenceDiagram
    actor Customer
    participant Browser
    participant Auth as Authentication Blueprint
    participant User as User Model
    participant DB as Configured Database
    participant Login as Flask-Login

    Customer->>Browser: Open Login Page
    Browser->>Auth: Submit Email and Password
    Auth->>User: Find User by Email
    User->>DB: Query User
    DB-->>User: Return User Record
    User-->>Auth: Return User

    Auth->>Auth: Verify Password Hash

    alt Valid Credentials
        Auth->>Login: Login User
        Login-->>Auth: Authentication Successful
        Auth-->>Browser: Redirect to Dashboard
        Browser-->>Customer: Display Dashboard
    else Invalid Credentials
        Auth-->>Browser: Display Login Error
        Browser-->>Customer: Show Error Message
    end
```

## 3. Shopping Cart Sequence

```mermaid
sequenceDiagram
    actor Customer
    participant Browser
    participant Flask as Cart Blueprint
    participant Menu as MenuItem Model
    participant Session as Flask Session
    participant DB as Configured Database

    Customer->>Browser: Open Menu
    Browser->>Flask: Request Menu Items
    Flask->>Menu: Retrieve Menu Items
    Menu->>DB: Query Available Items
    DB-->>Menu: Return Menu Records
    Menu-->>Flask: Return Menu Items
    Flask-->>Browser: Display Menu

    Customer->>Browser: Select Item and Size
    Browser->>Flask: POST /cart/add

    Flask->>Menu: Validate Item
    Menu->>DB: Retrieve Item
    DB-->>Menu: Return Item Details

    Flask->>Flask: Validate Availability and Price
    Flask->>Session: Add Item to Cart
    Session-->>Flask: Cart Updated

    Flask-->>Browser: Redirect to Menu
    Browser-->>Customer: Display Success Message
```

## 4. Checkout Sequence

```mermaid
sequenceDiagram
    actor Customer
    participant Browser
    participant Flask as Cart Blueprint
    participant Session as Flask Session
    participant Billing as Cart Calculation
    participant Models as SQLAlchemy Models
    participant DB as Configured Database

    Customer->>Browser: Open Shopping Cart
    Browser->>Flask: POST /checkout

    Flask->>Flask: Verify Authentication
    Flask->>Session: Retrieve Cart
    Session-->>Flask: Return Cart Items

    alt Cart is Empty
        Flask-->>Browser: Display Empty Cart Message
        Browser-->>Customer: Return to Cart
    else Cart Contains Items
        Flask->>Billing: Calculate Totals
        Billing-->>Flask: Subtotal, Tax and Total

        Flask->>Models: Create Order
        Models->>DB: Insert Order
        DB-->>Models: Return Order ID

        Flask->>Models: Create OrderItems
        Models->>DB: Insert Order Items
        DB-->>Models: Confirm Database Changes

        Flask->>DB: Commit Transaction
        DB-->>Flask: Confirm Successful Commit

        Flask->>Session: Save Last Order ID
        Flask->>Session: Save Last Order Details
        Flask->>Session: Clear Cart

        Flask-->>Browser: Redirect to Confirmation
        Browser-->>Customer: Display Confirmation Page
    end
```

## 5. Order Confirmation Sequence

```mermaid
sequenceDiagram
    actor Customer
    participant Browser
    participant Flask as Cart Blueprint
    participant Session as Flask Session
    participant Models as Order Model
    participant DB as Configured Database

    Customer->>Browser: Open Order Confirmation
    Browser->>Flask: GET /order-confirmation

    Flask->>Flask: Verify Authentication
    Flask->>Session: Retrieve Last Order ID
    Session-->>Flask: Return Order ID

    alt No Recent Order
        Flask-->>Browser: Redirect to Shopping Cart
    else Order ID Exists
        Flask->>Models: Retrieve Order
        Models->>DB: Query Order and Items
        DB-->>Models: Return Order Details

        Models-->>Flask: Return Order

        Flask->>Flask: Verify Order Ownership

        alt Order Belongs to Customer
            Flask-->>Browser: Render Confirmation
            Browser-->>Customer: Display Order Details
        else Order Not Found or Not Owned
            Flask-->>Browser: Redirect to Cart
        end
    end
```

## 6. Summary

The Sequence Diagrams demonstrate:

- Authentication and password verification.
- Menu item retrieval and validation.
- Shopping cart operations using Flask sessions.
- Checkout calculations and order creation.
- Database transaction handling.
- Order confirmation and ownership verification.

The diagrams use the configured database rather than assuming a specific database engine.
