
# BLA7MA Restaurant Ordering System

A web-based restaurant ordering and management system built with Python, Flask, and SQLite.

## 1. Project Overview

BLA7MA is a restaurant ordering web application that allows customers to browse food items, manage shopping carts, place orders, and view order confirmations.

The system also provides administrative features for managing menu items, prices, availability, and customer orders.

## 2. Main Features

### Customer Features
- User registration and login.
- Secure password hashing.
- Browse restaurant menu.
- View food images and prices.
- Shopping cart management.
- Add, update, and remove cart items.
- Calculate subtotal, tax (10%), and total.
- Guest checkout without registration.
- Order confirmation.
- Customer dashboard.
- Personal order history.

### Administrator Features
- Admin authentication and access control.
- Add new menu items.
- Update menu item prices.
- Delete menu items.
- Change item availability.
- View customer orders.
- Update order statuses.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| Flask | Web framework |
| Flask-SQLAlchemy | Database management |
| SQLite | Database |
| Flask-Login | Authentication |
| Flask-WTF | CSRF protection |
| HTML | Page structure |
| CSS | Styling |
| JavaScript | Client-side interactions |
| Git & GitHub | Version control |
| GitHub Actions | Automated testing |

## 4. Project Structure

```text
BLA7MA/
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── docs/
│   ├── agile/
│   │   ├── project-backlog.md
│   │   └── scrum-meeting-notes.md
│   │
│   ├── diagrams/
│   │   ├── class-diagram.md
│   │   ├── sequence-diagram.md
│   │   ├── system-architecture.md
│   │   └── use-case.md
│   │
│   └── SRS.md
│
├── web_app/
│   ├── __init__.py
│   ├── auth.py
│   ├── dashboard.py
│   ├── cart_routes.py
│   ├── menu_routes.py
│   ├── orders.py
│   ├── models.py
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   │
│   ├── templates/
│   │
│   └── tests/
│       ├── test_auth.py
│       └── test_menu_routes.py
│
├── tests/
│   ├── test_cart.py
│   └── test_checkout.py
│
├── app.py
├── main.py
├── menu.py
├── menu_service.py
├── order.py
├── billing.py
├── restaurant_project.py
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Requirements
- Python 3.12
- Git
- pip

### Step 1: Clone the Repository

```bash
git clone https://github.com/OmarMagic2274/BLA7MA.git
cd BLA7MA
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Set a secure SECRET_KEY before deploying the application.

### Step 6: Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 6. Running Automated Tests

Run the complete test suite:

```bash
python -m unittest discover -v
```

The test suite covers:
- Billing calculations.
- Menu operations.
- Order management.
- Shopping cart functionality.
- Checkout operations.
- User authentication.
- Menu administration routes.

The project previously passed 59 automated tests locally.

## 7. Continuous Integration

GitHub Actions is configured to automatically install dependencies and execute the Python test suite when supported pushes and pull requests occur.

Workflow location:

```text
.github/workflows/python-tests.yml
```

## 8. Documentation

Additional project documentation is available in the `docs/` directory.

- SRS: Software Requirements Specification.
- Project Backlog: Agile task tracking.
- Scrum Meeting Notes: Team meeting records.
- Class Diagram: Main application models.
- Sequence Diagram: Customer ordering workflow.
- Use Case Diagram: System actors and interactions.
- System Architecture: Application architecture.

## 9. Live Application

**Live Deployment URL:** Pending deployment.

The live application URL will be added here after successful deployment and verification.

## 10. Team Members

- Omar: Billing, authentication, application integration, testing, and CI/CD.
- Ibrahim: Menu management and menu functionality.
- Fares: Order management and shopping cart/checkout contributions.

## 11. Future Improvements

- Online payment gateway integration.
- Delivery tracking.
- Improved reporting and analytics.
- Additional automated integration tests.

---

**BLA7MA Restaurant Ordering System — Phase 2 Project**
