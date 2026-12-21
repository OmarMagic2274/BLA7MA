# BLA7MA Restaurant Ordering System

## Software Requirements Specification (SRS)

**Version:** 1.1  
**Date:** December 2026  
**Project:** BLA7MA Restaurant Ordering System

---

## 1. Introduction

### 1.1 Purpose

This document defines the software requirements for the BLA7MA Restaurant Ordering System. It describes the system's functionality, users, constraints, database structure, and technical requirements.

### 1.2 Project Overview

BLA7MA is a web-based restaurant ordering and management system developed using Python and Flask.

The system allows registered customers to browse restaurant menu items, manage shopping carts containing multiple products, place orders, and view order confirmations and order history.

Administrators can manage menu items, update prices, control item availability, and manage customer orders.

### 1.3 Intended Audience

This document is intended for:

- Project team members.
- Software developers.
- Project supervisors.
- System testers.
- Project stakeholders.

---

## 2. Project Scope

### 2.1 In Scope

The system provides:

- User registration and authentication.
- Customer login and logout.
- Login-first access to protected customer features.
- Restaurant menu browsing.
- Menu search and filtering.
- Food images and price display.
- Shopping cart management.
- Adding multiple products to one cart.
- Updating product quantities.
- Removing cart items.
- Checkout and order creation.
- Automatic subtotal, tax, and total calculation.
- Order confirmation.
- Customer dashboard.
- Personal order history.
- Administrative menu management.
- Administrative order management.
- Order status updates.

### 2.2 Out of Scope

The following features are not included in the current system:

- Online payment gateway integration.
- Real-time delivery tracking.
- Native Android or iOS applications.
- Live chat support.
- External restaurant delivery integrations.
- Automated delivery assignment.

---

## 3. User Classes and Roles

### 3.1 Visitor

A visitor can:

- Access the login page.
- Create a new customer account.
- View the available authentication options.

Protected restaurant ordering features require authentication.

### 3.2 Registered Customer

A registered customer can:

- Create an account.
- Log in and log out.
- Browse the restaurant menu.
- Search and filter menu items.
- Add multiple items to the shopping cart.
- Select product sizes when applicable.
- Update item quantities.
- Remove items from the cart.
- Place an order after logging in.
- View order confirmation.
- Access the personal dashboard.
- View previous orders.

### 3.3 Administrator

An administrator can:

- Log in to the administrative system.
- Add new menu items.
- Update menu item prices.
- Change item availability.
- Delete menu items.
- View customer orders.
- Update order statuses.

Administrative operations require administrator privileges.

---

## 4. Functional Requirements

### FR-01: User Registration

The system shall allow new customers to create accounts using a username, email, and password.

### FR-02: User Authentication

The system shall allow registered users to log in using their email and password.

### FR-03: User Logout

The system shall allow authenticated users to log out securely.

### FR-04: Login-First Access

The system shall require users to authenticate before accessing protected restaurant ordering features.

### FR-05: Menu Browsing

The system shall display restaurant menu items with their names, categories, prices, availability, and images when available.

### FR-06: Menu Search and Filtering

The system shall allow customers to search for menu items and filter items by category and availability.

### FR-07: Shopping Cart

The system shall allow authenticated customers to add multiple menu items to their shopping carts.

### FR-08: Cart Management

The system shall allow customers to update item quantities and remove individual items from their carts.

### FR-09: Multiple Item Checkout

The system shall allow customers to place one order containing multiple cart items.

### FR-10: Billing and Tax Calculation

The system shall calculate:

- Subtotal based on item prices and quantities.
- Tax at a rate of 10%.
- Final total amount.

### FR-11: Checkout

The system shall allow authenticated customers to submit their shopping carts and create orders.

### FR-12: Order Confirmation

The system shall display an order confirmation after successful checkout, including order information and calculated totals.

### FR-13: Customer Dashboard

The system shall provide registered customers with a dashboard containing account information and order statistics.

### FR-14: Order History

The system shall allow registered customers to view their previous orders.

### FR-15: Menu Administration

The system shall allow administrators to add, update, and delete menu items.

### FR-16: Price Management

The system shall allow administrators to update menu item prices.

### FR-17: Availability Management

The system shall allow administrators to change menu item availability.

### FR-18: Order Management

The system shall allow administrators to view customer orders.

### FR-19: Order Status Management

The system shall allow administrators to update order statuses.

---

## 5. Non-Functional Requirements

### 5.1 Performance

- The system should respond to normal user requests within a reasonable time.
- Menu information should be retrieved efficiently.
- Database operations should avoid unnecessary processing.

### 5.2 Security

- Passwords must be stored as hashed values.
- Administrative pages must require administrator authorization.
- Protected customer pages must require authentication.
- Form submissions should use CSRF protection.
- Database connection settings and production secrets should be configured through environment variables.

### 5.3 Reliability

- The system should handle invalid user inputs without crashing.
- Order information should be stored consistently.
- Database transactions should preserve data integrity.
- Failed checkout operations should not leave partially committed orders.

### 5.4 Usability

- The interface should be simple and understandable.
- Navigation should be clear.
- Customers should be able to manage multiple cart items easily.
- Order totals should be clearly displayed.

### 5.5 Maintainability

- The application should use modular code.
- Different application responsibilities should be separated into modules.
- Automated tests should help identify software defects.
- Source code should be maintained using Git and GitHub.

---

## 6. System Requirements

### 6.1 Software Requirements

- Programming Language: Python 3.12.
- Web Framework: Flask.
- Database Management: Flask-SQLAlchemy.
- Database: SQLite for local development/testing and configurable database connections for deployment.
- Production Database: PostgreSQL when configured through DATABASE_URL.
- Authentication: Flask-Login.
- CSRF Protection: Flask-WTF.
- Frontend: HTML, CSS, and JavaScript.
- Version Control: Git and GitHub.
- Automated Testing: Python unittest.
- Continuous Integration: GitHub Actions.
- Hosting Platform: EthioDeploy.

### 6.2 Hardware Requirements

Minimum development environment:

- Processor: Dual-core processor.
- RAM: 4 GB.
- Storage: 1 GB available space.
- Internet connection for development and GitHub access.

---

## 7. Database Requirements

The system uses SQLAlchemy ORM to manage database operations.

The database connection is configured through the DATABASE_URL environment variable.

### 7.1 User Entity

Stores:

- User ID.
- Username.
- Email.
- Password hash.
- User role.

### 7.2 MenuItem Entity

Stores:

- Item ID.
- Item name.
- Category.
- Prices.
- Availability.
- Image path.
- Creation date.

### 7.3 Order Entity

Stores:

- Order ID.
- User ID.
- Subtotal.
- Tax.
- Total.
- Order status.
- Creation date.

The current database model allows a nullable user reference, although the implemented checkout route requires an authenticated customer.

### 7.4 OrderItem Entity

Stores:

- Order item ID.
- Order ID.
- Item name.
- Selected size.
- Unit price.
- Quantity.

Each order can contain multiple order items.

---

## 8. System Constraints

- The system is developed using Python and Flask.
- SQLAlchemy is used for database operations.
- The database connection depends on the configured DATABASE_URL.
- SQLite can be used for local development and automated tests.
- PostgreSQL can be used in the production environment.
- Shopping cart information is maintained using Flask sessions.
- Customers must authenticate before accessing protected cart and checkout functionality.
- Administrative functions require administrator privileges.
- The current version does not include an external payment gateway.
- The system requires the appropriate environment variables to run in production.

---

## 9. Assumptions and Dependencies

- Users have access to a modern web browser.
- The application environment has the required Python dependencies installed.
- The configured database is available when the application runs.
- Administrators have valid administrator accounts.
- Menu items are maintained by authorized administrators.
- The production environment provides the required environment variables.
- An internet connection is available for accessing the deployed application.

---

## 10. Conclusion

The BLA7MA Restaurant Ordering System provides a web-based solution for restaurant menu browsing and order management.

The system supports user authentication, menu browsing, multiple-item shopping cart functionality, order processing, billing calculations, customer dashboards, and administrative operations.

The application uses a modular Flask architecture, database integration, security mechanisms, and automated testing to support reliable development and maintenance.

This document establishes the software requirements that guide the development, testing, deployment, and future improvement of the BLA7MA Restaurant Ordering System.

---

**End of Document**

**BLA7MA Restaurant Ordering System - Phase 2**