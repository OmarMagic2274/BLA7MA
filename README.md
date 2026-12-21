# BLA7MA Restaurant Ordering System

A full-stack restaurant ordering and management web application built using Python, Flask, and SQLAlchemy.

BLA7MA allows customers to register, log in, browse restaurant menus, add multiple items to their shopping carts, place orders, and track their order history. Administrators can manage menu items, prices, availability, and customer orders.

---

## 1. Project Overview

BLA7MA is designed to provide a convenient online restaurant ordering experience.

The system includes two main interfaces:

- **Customer Interface:** Account registration, login, menu browsing, shopping cart, checkout, order confirmation, and personal dashboard.
- **Administrator Interface:** Menu management, price updates, item availability, deletion, and order management.

The application uses a database to store user accounts, menu items, orders, and order details.

---

## 2. Main Features

### Customer Features

- User registration and login.
- Secure password hashing.
- Authentication and session management.
- Login required before accessing the restaurant.
- Browse restaurant menu items.
- Display food images, categories, and prices.
- Search and filter menu items.
- Add multiple food items to the shopping cart.
- Select different sizes when available.
- Update item quantities.
- Remove items from the cart.
- Calculate subtotal, tax (10%), and total.
- Checkout with multiple items in one order.
- Order confirmation page.
- Personal customer dashboard.
- View previous orders and total spending.

### Administrator Features

- Administrator authentication.
- Role-based access control.
- Add new menu items.
- Update menu item prices.
- Support single-price and size-based items.
- Delete menu items.
- Change item availability.
- View and manage customer orders.
- Update order statuses.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| Flask | Web framework |
| Flask-SQLAlchemy | Database ORM |
| SQLite | Local development database |
| PostgreSQL | Production database |
| Neon | Hosted PostgreSQL database |
| Flask-Login | User authentication |
| Flask-WTF | CSRF protection |
| HTML5 | Page structure |
| CSS3 | User interface styling |
| JavaScript | Interactive features |
| Git | Version control |
| GitHub | Source code hosting |
| GitHub Actions | Automated testing |
| EthioDeploy | Application hosting and deployment |

---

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
├── cart.py
├── order.py
├── billing.py
├── requirements.txt
└── README.md
```

---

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
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env.local` file in the project root.

For local development with SQLite:

```env
SECRET_KEY=local-development-key
DATABASE_URL=sqlite:///bla7ma.db
```

**Important:**
- Use a secure, randomly generated SECRET_KEY outside local development.
- Never commit `.env.local` or production credentials to GitHub.
- Production environment variables must be configured through the hosting platform.

### Step 6: Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

## 6. Running Automated Tests

The project uses Python's built-in `unittest` framework.

Run all tests:

```bash
python -m unittest discover -v
```

### Test Coverage

The automated test suite covers:

- Billing calculations.
- Tax calculations.
- Menu validation.
- Menu service operations.
- Shopping cart functionality.
- Adding multiple items.
- Quantity updates and item removal.
- Checkout operations.
- Order creation and confirmation.
- User registration and authentication.
- Login and logout.
- Dashboard access protection.
- Menu administration.
- Administrator authorization.

### Test Results

The project successfully passed **59 automated tests** in the latest reported successful test run.

---

## 7. Continuous Integration and Deployment (CI/CD)

BLA7MA uses GitHub Actions and EthioDeploy to automate software testing and application deployment.

### 7.1 Continuous Integration (CI)

GitHub Actions automatically runs the Python test suite when:

- Code is pushed to any branch.
- A Pull Request targets the main branch.

The CI workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs project dependencies.
4. Verifies required environment dependencies.
5. Executes all automated tests using unittest.

**Workflow Configuration:**

`.github/workflows/python-tests.yml`

### 7.2 Continuous Deployment (CD)

EthioDeploy is connected to the GitHub repository and configured to deploy the application from the main branch.

The deployment process includes:

- Retrieving the latest source code.
- Installing required dependencies.
- Building and starting the Flask application.
- Performing deployment health checks.

New commits pushed to the configured production branch trigger the deployment process.

### 7.3 Pipeline Monitoring and Failure Handling

The project uses the following monitoring mechanisms:

- GitHub Actions displays test execution results.
- Failed test runs provide error logs for debugging.
- EthioDeploy provides deployment status and build logs.
- Failed deployments can be investigated and manually redeployed.

### 7.4 Production Deployment

**Live Application:**

https://bla7ma.ethiodeploy.app/menu

**Hosting Platform:** EthioDeploy

**Production Branch:** main

### 7.5 Test Results

The automated test suite successfully passed all 59 tests in the latest reported successful run.

GitHub Actions is configured to execute tests automatically on supported pushes and pull requests.

---

## 8. Database Configuration

The application uses SQLAlchemy for database operations.

### Local Development

SQLite is used for local development.

### Production Environment

PostgreSQL is used as the production database, hosted through Neon.

The database connection is configured using the `DATABASE_URL` environment variable.

The application includes database models for:

- Users
- Menu Items
- Orders
- Order Items

---

## 9. Documentation

Additional technical and project management documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| SRS | Software Requirements Specification |
| Project Backlog | Agile task tracking |
| Scrum Meeting Notes | Team meeting records |
| Class Diagram | Main application classes and relationships |
| Sequence Diagram | Customer ordering workflow |
| Use Case Diagram | System actors and interactions |
| System Architecture | Application architecture |

---

## 10. Version Control and Collaboration

Git and GitHub are used to manage source code and team collaboration.

The project uses:

- Git commits to track changes.
- GitHub branches for development.
- Pull Requests for reviewing and merging contributions.
- GitHub Issues to organize tasks and project milestones.
- GitHub Actions for automated testing.

Repository:

https://github.com/OmarMagic2274/BLA7MA

---

## 11. Team Members

- **Omar:** Billing, authentication, application integration, testing, and CI/CD.
- **Ibrahim:** Menu management and menu functionality.
- **Fares:** Order management and shopping cart/checkout contributions.

---

## 12. Future Improvements

Potential future enhancements include:

- Online payment gateway integration.
- Delivery tracking.
- Improved reporting and analytics.
- Customer reviews and ratings.
- Additional automated integration tests.
- Enhanced administrator analytics.

---

**BLA7MA Restaurant Ordering System — Phase 2 Project**

