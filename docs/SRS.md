\# BLA7MA Restaurant Ordering System

\## Software Requirements Specification (SRS)



\*\*Version:\*\* 1.0  

\*\*Date:\*\* December 2026  

\*\*Project:\*\* BLA7MA Restaurant Ordering System



\---



\## 1. Introduction



\### 1.1 Purpose



This document defines the software requirements for the BLA7MA Restaurant Ordering System. It describes the system's functionality, users, constraints, and technical requirements.



\### 1.2 Project Overview



BLA7MA is a web-based restaurant ordering system developed using Python and Flask. It allows customers to browse food items, manage shopping carts, place orders, and view order confirmations.



Administrators can manage menu items, update prices, control item availability, and manage customer orders.



\### 1.3 Intended Audience



This document is intended for:

\- Project team members.

\- Software developers.

\- Project supervisors.

\- System testers.

\- Project stakeholders.



\---



\## 2. Project Scope



\### 2.1 In Scope



The system provides:

\- User registration and authentication.

\- Customer login and logout.

\- Restaurant menu browsing.

\- Shopping cart management.

\- Guest checkout.

\- Order creation and confirmation.

\- Customer dashboard.

\- Order history.

\- Administrative menu management.

\- Administrative order management.

\- Order status updates.



\### 2.2 Out of Scope



The following features are not included in the current system:

\- Online payment gateway integration.

\- Real-time delivery tracking.

\- Native Android or iOS applications.

\- Live chat support.

\- External restaurant delivery integrations.



\---



\## 3. User Classes and Roles



\### 3.1 Guest Customer



A guest customer can:

\- Browse available menu items.

\- Add items to the shopping cart.

\- Update quantities.

\- Remove items from the cart.

\- Complete checkout without creating an account.

\- View order confirmation.



\### 3.2 Registered Customer



A registered customer can:

\- Create an account.

\- Log in and log out.

\- Browse the menu.

\- Manage the shopping cart.

\- Place orders.

\- View personal dashboard.

\- View previous orders.



\### 3.3 Administrator



An administrator can:

\- Log in to the administrative system.

\- Add new menu items.

\- Update menu item prices.

\- Change item availability.

\- Delete menu items.

\- View customer orders.

\- Update order statuses.



\---



\## 4. Functional Requirements



\### FR-01: User Registration



The system shall allow new customers to create accounts using a username, email, and password.



\### FR-02: User Authentication



The system shall allow registered users to log in using their email and password.



\### FR-03: User Logout



The system shall allow authenticated users to log out securely.



\### FR-04: Menu Browsing



The system shall display available restaurant menu items with their names, categories, prices, and images when available.



\### FR-05: Shopping Cart



The system shall allow customers to add menu items to their shopping carts.



\### FR-06: Cart Management



The system shall allow customers to update item quantities and remove items from their carts.



\### FR-07: Checkout



The system shall calculate the subtotal, tax, and total amount during checkout.



\### FR-08: Guest Checkout



The system shall allow guest customers to place orders without registering or logging in.



\### FR-09: Order Confirmation



The system shall display an order confirmation after successful checkout.



\### FR-10: Customer Dashboard



The system shall provide registered customers with a dashboard containing account information and order statistics.



\### FR-11: Order History



The system shall allow registered customers to view their previous orders.



\### FR-12: Menu Administration



The system shall allow administrators to add, update, and delete menu items.



\### FR-13: Price Management



The system shall allow administrators to update menu item prices.



\### FR-14: Availability Management



The system shall allow administrators to change menu item availability.



\### FR-15: Order Management



The system shall allow administrators to view customer orders.



\### FR-16: Order Status Management



The system shall allow administrators to update order statuses.



\---



\## 5. Non-Functional Requirements



\### 5.1 Performance



\- The system should respond to normal user requests within a reasonable time.

\- Menu information should be retrieved efficiently.

\- Database operations should avoid unnecessary processing.



\### 5.2 Security



\- Passwords must be stored as hashed values.

\- Administrative pages must require administrator authorization.

\- Customer accounts must be protected from unauthorized access.

\- Form submissions should use CSRF protection.



\### 5.3 Reliability



\- The system should handle invalid user inputs without crashing.

\- Order information should be stored consistently.

\- Database operations should preserve data integrity.



\### 5.4 Usability



\- The interface should be simple and understandable.

\- Navigation should be clear.

\- Customers should be able to complete orders easily.



\### 5.5 Maintainability



\- The application should use modular code.

\- Different application responsibilities should be separated into modules.

\- Automated tests should help identify software defects.



\---



\## 6. System Requirements



\### 6.1 Software Requirements



\- Operating System: Windows or Linux.

\- Programming Language: Python 3.12.

\- Web Framework: Flask.

\- Database: SQLite.

\- ORM: Flask-SQLAlchemy.

\- Authentication: Flask-Login.

\- Frontend: HTML, CSS, and JavaScript.

\- Version Control: Git and GitHub.



\### 6.2 Hardware Requirements



Minimum development environment:

\- Processor: Dual-core processor.

\- RAM: 4 GB.

\- Storage: 1 GB available space.

\- Internet connection for development and GitHub access.



\---



\## 7. Database Requirements



The system uses SQLite with Flask-SQLAlchemy.



\### 7.1 User Entity



Stores:

\- User ID.

\- Username.

\- Email.

\- Password hash.

\- User role.



\### 7.2 MenuItem Entity



Stores:

\- Item ID.

\- Item name.

\- Category.

\- Prices.

\- Availability.

\- Image path.

\- Creation date.



\### 7.3 Order Entity



Stores:

\- Order ID.

\- User ID (nullable for guest orders).

\- Subtotal.

\- Tax.

\- Total.

\- Order status.

\- Creation date.



\### 7.4 OrderItem Entity



Stores:

\- Order item ID.

\- Order ID.

\- Item name.

\- Selected size.

\- Unit price.

\- Quantity.



\---



\## 8. System Constraints



\- The system is developed using Python and Flask.

\- SQLite is used as the database.

\- Shopping cart information is maintained using Flask sessions.

\- Guest checkout is supported.

\- Administrative functions require administrator privileges.

\- The current version does not include an external payment gateway.



\---



\## 9. Assumptions and Dependencies



\- Users have access to a modern web browser.

\- The application environment has the required Python dependencies installed.

\- The database is available when the application runs.

\- Administrators have valid administrator accounts.

\- Menu items are maintained by authorized administrators.



\---



\## 10. Conclusion



The BLA7MA Restaurant Ordering System provides a web-based solution for restaurant menu browsing and order management.



The system supports guest and registered customers, shopping cart functionality, order processing, and administrative operations.



This document establishes the requirements that guide the development, testing, and future improvement of the application.



\---



\*\*End of Document\*\*



