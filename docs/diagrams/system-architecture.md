# BLA7MA - System Architecture Diagram

## 1. Overview

BLA7MA is a web-based restaurant ordering system developed using Python and Flask.

The application follows a modular architecture consisting of a presentation layer, application layer, session management, and database layer.

## 2. System Architecture Diagram

```mermaid
flowchart TB
    Customer[Customer / Guest]
    Admin[Administrator]

    subgraph Presentation["Presentation Layer"]
        HTML[HTML Templates]
        CSS[CSS Files]
        JS[JavaScript Files]
    end

    subgraph Application["Flask Application Layer"]
        Auth[Authentication Blueprint]
        Dashboard[Dashboard Blueprint]
        Menu[Menu Management Blueprint]
        Cart[Shopping Cart Blueprint]
        Orders[Order Management Blueprint]
    end

    subgraph Session["Session Management"]
        UserSession[Flask Login Session]
        CartSession[Shopping Cart Session]
    end

    subgraph Database["Database Layer - SQLite"]
        UserDB[(User)]
        MenuDB[(MenuItem)]
        OrderDB[(Order)]
        OrderItemDB[(OrderItem)]
    end

    Customer --> HTML
    Admin --> HTML

    HTML --> Auth
    HTML --> Dashboard
    HTML --> Menu
    HTML --> Cart
    HTML --> Orders

    CSS --> HTML
    JS --> HTML

    Auth --> UserSession
    Dashboard --> UserDB
    Menu --> MenuDB
    Cart --> CartSession
    Cart --> MenuDB
    Cart --> OrderDB
    Cart --> OrderItemDB
    Orders --> OrderDB

    Auth --> UserDB
    UserDB --> OrderDB
    OrderDB --> OrderItemDB
```

## 3. Architecture Layers

### A. Presentation Layer
- HTML templates display application pages.
- CSS provides visual styling.
- JavaScript handles client-side interactions.

### B. Application Layer
- Authentication Blueprint handles registration, login, and logout.
- Dashboard Blueprint displays customer account information and order history.
- Menu Blueprint handles menu display and administrative menu operations.
- Cart Blueprint handles shopping cart operations, checkout, and confirmation.
- Orders Blueprint handles administrative order management.

### C. Session Management
- Flask-Login manages authenticated user sessions.
- Flask Session stores shopping cart data and recent order information.
- Guest customers can use the shopping cart and checkout without registration.

### D. Database Layer
SQLite stores persistent application data through Flask-SQLAlchemy.

The database contains:
- User
- MenuItem
- Order
- OrderItem

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| Flask-Login | User authentication |
| Flask-SQLAlchemy | Database integration |
| SQLite | Database storage |
| HTML | Page structure |
| CSS | User interface styling |
| JavaScript | Client-side interactions |
| Git and GitHub | Version control and collaboration |

## 5. Data Flow

1. Users access the application through the web interface.
2. Flask receives requests and routes them to the appropriate blueprint.
3. Application modules process user requests.
4. Session management stores temporary cart and login information.
5. SQLAlchemy communicates with SQLite for persistent data.
6. Flask returns the appropriate HTML response to the user.
```