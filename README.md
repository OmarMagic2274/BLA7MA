# BLA7MA Restaurant Ordering System

A full-stack restaurant ordering and management web application built with Python, Flask, SQLAlchemy, and PostgreSQL.

## 1. Project Overview

BLA7MA is a web-based restaurant ordering system that provides customers with an easy way to browse food items, manage shopping carts, place orders, and track their order history.

The system also provides an administrative interface for managing menu items, prices, availability, and customer orders.

The application uses authentication to protect customer and administrative functionality.

## 2. Main Features

### Customer Features
- User registration and login.
- Secure password hashing.
- Authentication-protected access.
- Browse restaurant menu with food images.
- Search and filter menu items.
- View product prices and available sizes.
- Add multiple products to the shopping cart.
- Update item quantities.
- Remove products from the cart.
- Automatic subtotal, tax (10%), and total calculation.
- Checkout and order confirmation.
- Personal customer dashboard.
- View personal order history.

### Administrator Features
- Admin authentication and role-based access.
- Add new menu items.
- Update menu item prices.
- Delete menu items.
- Change item availability.
- View and manage customer orders.
- Update order statuses.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| Flask | Web application framework |
| Flask-SQLAlchemy | Database ORM |
| PostgreSQL (Neon) | Production database |
| SQLite | Local development and testing |
| Flask-Login | User authentication |
| Flask-WTF | CSRF protection |
| HTML5 | Page structure |
| CSS3 | Interface styling |
| JavaScript | Client-side interactions |
| Git & GitHub | Version control |
| GitHub Actions | Continuous integration |
| Gunicorn | Production WSGI server |
| Nixpacks | Deployment build configuration |
| EthioDeploy | Application hosting |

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
│   ├── test_billing.py
│   ├── test_menu.py
│   ├── test_menu_service.py
│   ├── test_order.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── app.py
├── main.py
├── menu.py
├── menu_service.py
├── order.py
├── billing.py
├── requirements.txt
└── README.md
```

## 5. Installation and Local Setup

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
py -3.12 -m venv .venv
```

### Step 3: Activate the Environment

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

Create a `.env.local` file in the project root.

Configure:

```env
SECRET_KEY=your-secure-secret-key
DATABASE_URL=your-database-connection-string
```

Use a valid database connection string and never commit production credentials to GitHub.

### Step 6: Run the Application

Run the Flask application using its application factory:

```bash
flask --app "web_app:create_app" run
```

Open the following address:

```text
http://127.0.0.1:5000
```

## 6. Database Configuration

The application uses Flask-SQLAlchemy for database operations.

- SQLite can be used for local development and automated tests.
- Neon PostgreSQL is used for production deployment.
- Database configuration is provided through environment variables.
- SQLAlchemy manages database models and relationships.

## 7. Automated Testing

Run the complete automated test suite:

```bash
python -m unittest discover -v
```

The tests cover:

- Billing calculations.
- Menu validation and operations.
- Menu management services.
- Order calculations.
- Shopping cart operations.
- Adding multiple products.
- Quantity updates and item removal.
- Checkout and order confirmation.
- User registration and authentication.
- Authentication protection.
- Administrative menu routes.

### Latest Verified Test Results

```text
Ran 59 tests

OK
```

All 59 tests passed in the latest verified test execution.

## 8. Continuous Integration (CI)

GitHub Actions is configured to automatically install project dependencies and execute the Python test suite.

Workflow location:

```text
.github/workflows/python-tests.yml
```

The workflow runs on pushes to branches and pull requests targeting the main branch.

GitHub Actions provides automated verification of the project's test suite.

## 9. Production Deployment

BLA7MA is deployed using EthioDeploy.

### Production Configuration

- Hosting: EthioDeploy.
- Application framework: Flask.
- Production server: Gunicorn.
- Build system: Nixpacks.
- Production database: Neon PostgreSQL.
- Configuration: Environment variables.

### Production Start Command

```bash
gunicorn --bind 0.0.0.0:$PORT "web_app:create_app()"
```

### Live Application

**Main Website:**

https://bla7ma.ethiodeploy.app/

**Restaurant Menu:**

https://bla7ma.ethiodeploy.app/menu

The deployed application was manually tested, including authentication, menu browsing, shopping cart operations, checkout, customer dashboard, and administrative functionality.

## 10. Engineering Documentation

Additional engineering documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| SRS | Software Requirements Specification |
| Project Backlog | Agile project tasks and tracking |
| Scrum Meeting Notes | Team meeting documentation |
| Class Diagram | Application classes and relationships |
| Sequence Diagram | Ordering workflow |
| Use Case Diagram | Actors and system interactions |
| System Architecture | Application architecture |

## 11. Team Members

- **Omar:** Billing, authentication, application integration, testing, and CI/CD.
- **Ibrahim:** Menu management and menu functionality.
- **Fares:** Order management and shopping cart/checkout contributions.

## 12. Future Improvements

- Online payment gateway integration.
- Delivery tracking.
- Advanced reporting and analytics.
- Additional integration and security tests.
- Improved customer experience.

---

**BLA7MA Restaurant Ordering System — Phase 2 Project**