
# BLA7MA - System Architecture Diagram

## 1. Overview

BLA7MA is a web-based restaurant ordering and management system developed using Python and Flask.

The application follows a modular architecture that separates the presentation layer, application logic, session management, security, and database operations.

## 2. System Architecture Diagram

```mermaid
flowchart TB
    Customer[Registered Customer]
    Admin[Administrator]

    subgraph Presentation["Presentation Layer"]
        HTML[HTML Templates]
        CSS[CSS Stylesheets]
        JS[JavaScript]
    end

    subgraph Application["Flask Application Layer"]
        App[Flask Application Factory]

        Auth[Authentication Blueprint]
        Dashboard[Dashboard Blueprint]
        Menu[Menu Management Blueprint]
        Cart[Shopping Cart Blueprint]
        Orders[Order Management Blueprint]
    end

    subgraph Security["Security Layer"]
        Login[Flask-Login]
        CSRF[CSRF Protection]
        Hash[Password Hashing]
    end

    subgraph Sessions["Session Management"]
        UserSession[Authenticated User Session]
        CartSession[Shopping Cart Session]
        OrderSession[Recent Order Information]
    end

    subgraph DataAccess["Data Access Layer"]
        ORM[Flask-SQLAlchemy ORM]
    end

    subgraph Database["Configured Database"]
        UserDB[(User)]
        MenuDB[(MenuItem)]
        OrderDB[(Order)]
        ItemDB[(OrderItem)]
    end

    Customer --> HTML
    Admin --> HTML

    HTML --> App
    CSS --> HTML
    JS --> HTML

    App --> Auth
    App --> Dashboard
    App --> Menu
    App --> Cart
    App --> Orders

    Auth --> Login
    Auth --> Hash
    Auth --> UserSession
    Auth --> CSRF

    Dashboard --> Login
    Dashboard --> ORM

    Menu --> ORM
    Cart --> Login
    Cart --> CartSession
    Cart --> OrderSession
    Cart --> ORM

    Orders --> Login
    Orders --> ORM

    CSRF --> App

    ORM --> UserDB
    ORM --> MenuDB
    ORM --> OrderDB
    ORM --> ItemDB

    UserDB --> OrderDB
    OrderDB --> ItemDB
```

## 3. Architecture Layers

### 3.1 Presentation Layer

The presentation layer provides the user interface.

Components:

- HTML templates for application pages.
- CSS stylesheets for visual design.
- JavaScript for client-side interactions.

### 3.2 Flask Application Layer

The Flask application uses an application factory and separate Blueprints.

Main components:

- Authentication Blueprint: Handles registration, login, and logout.
- Dashboard Blueprint: Provides customer dashboard functionality.
- Menu Blueprint: Handles menu display and menu administration.
- Cart Blueprint: Handles cart operations, checkout, and order confirmation.
- Orders Blueprint: Handles order-related application operations.

### 3.3 Security Layer

The security layer protects application resources.

Components:

- Flask-Login manages authenticated user sessions.
- Password hashing protects stored account passwords.
- CSRFProtect protects application form submissions.
- Login-required routes restrict access to authenticated users.
- Administrator authorization restricts administrative operations.

### 3.4 Session Management

Flask sessions maintain temporary application information.

The application uses sessions to store:

- Shopping cart items.
- Recent order ID.
- Recent order information.

Flask-Login separately manages authenticated user sessions.

### 3.5 Data Access Layer

Flask-SQLAlchemy provides the ORM functionality.

Responsibilities:

- Define database models.
- Execute database queries.
- Insert and update records.
- Manage database transactions.
- Maintain model relationships.

### 3.6 Database Layer

The application database is configured using the DATABASE_URL environment variable.

Supported configurations include:

- SQLite for local development.
- PostgreSQL for production deployment.

Main database entities:

- User
- MenuItem
- Order
- OrderItem

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| Flask | Web application framework |
| Flask-Login | Authentication |
| Flask-SQLAlchemy | ORM and database integration |
| SQLite | Local database |
| PostgreSQL | Production database configuration |
| Flask-WTF / CSRFProtect | Form security |
| HTML | Page structure |
| CSS | Interface styling |
| JavaScript | Client-side interactions |
| Git and GitHub | Version control |
| GitHub Actions | Automated testing |

## 5. Application Data Flow

1. A customer or administrator accesses the application through a browser.
2. The Flask application receives the HTTP request.
3. The appropriate Blueprint handles the request.
4. Authentication and authorization are checked when required.
5. Application logic processes the requested operation.
6. Flask sessions maintain temporary application information.
7. SQLAlchemy communicates with the configured database.
8. The application returns an HTML response to the browser.

## 6. Summary

The architecture separates user interface responsibilities, application logic, security, session management, and persistent data storage.

This modular structure improves maintainability, supports testing, and allows the application to use different database configurations for development and production.
