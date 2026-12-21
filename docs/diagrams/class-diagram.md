
# BLA7MA - Class Diagram

## 1. Overview

The Class Diagram represents the main database models used by the BLA7MA Restaurant Ordering System.

The application uses Flask-SQLAlchemy to define and manage its database entities.

The four main models are:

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
        +orders
        +is_admin
        +set_password(password)
        +check_password(password)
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
        +user
        +items
    }

    class OrderItem {
        +int id
        +int order_id
        +string item_name
        +string size
        +float unit_price
        +int quantity
        +order
    }

    User "0..1" --> "0..*" Order : places
    Order "1" *-- "0..*" OrderItem : contains
```

## 3. Class Responsibilities

### 3.1 User

The User model stores customer and administrator account information.

Responsibilities:

- Store usernames and email addresses.
- Store hashed passwords.
- Verify user passwords.
- Identify administrator accounts through the role property.
- Maintain relationships with customer orders.

### 3.2 MenuItem

The MenuItem model stores restaurant menu information.

Responsibilities:

- Store item names and categories.
- Support fixed-price menu items.
- Support size-based pricing.
- Track item availability.
- Store image paths.
- Record item creation dates.

### 3.3 Order

The Order model stores order information.

Responsibilities:

- Store customer order information.
- Associate orders with registered users when applicable.
- Store subtotal, tax, and total.
- Maintain order status.
- Record order creation dates.
- Maintain relationships with order items.

### 3.4 OrderItem

The OrderItem model represents individual items belonging to an order.

Responsibilities:

- Store purchased item names.
- Store selected item sizes.
- Store unit prices.
- Store item quantities.
- Associate each item with its parent order.

## 4. Relationships

### User and Order

- A User can have zero or multiple Orders.
- An Order can belong to zero or one User.
- The user_id foreign key is nullable to support the database structure for guest orders.

### Order and OrderItem

- An Order can contain zero or multiple OrderItems.
- Each OrderItem belongs to exactly one Order.
- Deleting an Order also deletes its associated OrderItems through cascade configuration.

### MenuItem and OrderItem

- MenuItem represents the current restaurant menu catalog.
- OrderItem stores a snapshot of purchased item information.
- There is no direct foreign key relationship between MenuItem and OrderItem in the current implementation.

## 5. Database Constraints and Security

- Usernames are unique.
- Email addresses are unique.
- Passwords are stored as hashes.
- OrderItem records require a valid Order.
- User roles distinguish customers from administrators.
- SQLAlchemy manages database relationships and persistence.

## 6. Summary

The Class Diagram represents the implemented database models and their relationships.

It demonstrates how user accounts, menu items, orders, and individual order items are organized within the application.
