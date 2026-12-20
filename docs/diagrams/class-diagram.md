# BLA7MA - Class Diagram

## 1. Overview

The Class Diagram represents the main database models of the BLA7MA Restaurant Ordering System and their relationships.

The system contains four main classes:

- User
- MenuItem
- Order
- OrderItem

## 2. Class Diagram

```mermaid
classDiagram

    class User {
        +int id
        +string username
        +string email
        +string password_hash
        +string role
        +set_password(password)
        +check_password(password)
        +is_admin
    }

    class MenuItem {
        +int id
        +string name
        +string category
        +JSON prices
        +boolean available
        +string image
        +datetime created_at
    }

    class Order {
        +int id
        +int user_id
        +float subtotal
        +float tax
        +float total
        +string status
        +datetime created_at
    }

    class OrderItem {
        +int id
        +int order_id
        +string item_name
        +string size
        +float unit_price
        +int quantity
    }

    User "0..1" --> "0..*" Order : places
    Order "1" *-- "0..*" OrderItem : contains
```

## 3. Class Responsibilities

### User
- Stores customer and administrator information.
- Handles password hashing and verification.
- Uses roles to distinguish administrators from customers.
- Can be associated with multiple orders.

### MenuItem
- Stores restaurant food items.
- Stores item names and categories.
- Supports fixed prices and size-based prices.
- Tracks product availability and image paths.

### Order
- Stores customer order information.
- Stores subtotal, tax, and total.
- Tracks order status.
- Can belong to a registered user or a guest.

### OrderItem
- Represents an individual item inside an order.
- Stores item name, selected size, unit price, and quantity.
- Belongs to one order.

## 4. Relationships

1. A User can place zero or multiple Orders.
2. An Order can belong to zero or one User because guest checkout is supported.
3. An Order contains zero or multiple OrderItems according to the database relationship.
4. Each OrderItem belongs to exactly one Order.
5. MenuItem represents the restaurant menu catalog. OrderItem stores a snapshot of the purchased item details.

## 5. Security and Data Management

- Passwords are stored as hashed values, not plain text.
- Username and email must be unique.
- Database relationships use foreign keys.
- Deleting an Order also deletes its associated OrderItems.
- User roles support access control.
```