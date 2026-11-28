
# BLA7MA Restaurant Ordering System

## Project Description
BLA7MA is a Python-based restaurant ordering system.
It allows customers to view the menu, select items,
choose sizes when available, and receive a receipt
including a 10% tax calculation.

## Features
- Display restaurant menu and prices.
- Support size-based and fixed-price items.
- Add multiple items to an order.
- Calculate order subtotal.
- Calculate 10% tax.
- Generate a final receipt.

## Project Structure
- main.py: Main application.
- menu.py: Menu management.
- order.py: Order management.
- billing.py: Billing and receipt.
- test_menu.py: Menu unit tests.
- test_order.py: Order unit tests.
- test_billing.py: Billing unit tests.

## Requirements
- Python 3.12

## Run the Application
```bash
python main.py
```

## Run All Tests
```bash
python -m unittest discover -v
```

## Team
- Omar: Billing, main integration, GitHub Actions, documentation.
- Ibrahim: Menu management.
- Fares: Order management.
