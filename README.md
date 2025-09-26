Coffee Shop — Object Relationships in Python

A simple, elegant Python project modeling customers, coffees, and orders.
Built to explore object relationships, data validation, and testing using pytest.

 Overview

This project simulates a small coffee shop system with three core entities:

Customer – Has a name, can place orders, and can retrieve the coffees they’ve ordered.

Coffee – Has a name, tracks all orders, and computes the average price.

Order – Represents a purchase made by a customer for a specific coffee at a certain price.

The project is designed to demonstrate OOP principles such as:

Class attributes (.all)

Encapsulation and validation

Relationships (many-to-many through Order)

Immutability for specific fields

Unit testing with pytest

 Project Structure
coffee_shop/
├── coffee.py         # Coffee class
├── customer.py       # Customer class
├── order.py          # Order class
├── debug.py          # Interactive debugging shell using ipdb
├── setup.py          # Optional setup file for packaging
├── requirements.txt  # Dependencies
├── tests/            # All pytest test files
│   ├── test_customer.py
│   ├── test_coffee.py
│   └── test_order.py
├── Pipfile / Pipfile.lock  # Pipenv files (optional)
└── __init__.py

 Installation & Setup
1. Clone the repository
git clone https://github.com/<your-username>/coffee_shop.git
cd coffee_shop

2. Create a virtual environment (choose one)
🔹 Option A: venv
python3 -m venv venv
source venv/bin/activate

🔹 Option B: pipenv
pipenv install
pipenv shell

3. Install dependencies

If you have a requirements.txt:

pip install -r requirements.txt


Or with Pipenv:

pipenv install

Running Tests

Tests are written with pytest. To run all tests:

pytest


You’ll get immediate feedback on:

Validation logic

Relationships

Immutability

Aggregate methods (like average price)

 Debugging

Explore your classes and relationships interactively using ipdb.

Run the debug script:

python debug.py


You’ll see output like:

=== Customers ===
[<Customer Alice>, <Customer Bob>]
=== Coffees ===
[<Coffee Latte>, <Coffee Espresso>]
=== Orders ===
[<Order Alice Latte $5.0>, ...]


Drop into the interactive debugger:

>>> Dropping into ipdb shell... type `exit` to quit
ipdb>


Inside ipdb, try:

p Customer.all
p alice.orders()
p latte.average_price()

 Core Classes
 Coffee

name: must be ≥ 3 characters

.orders(): returns list of orders for this coffee

.customers(): returns list of unique customers

.num_orders(): returns number of orders

.average_price(): returns average order price

 Customer

name: 1–15 chars, immutable

.orders(): returns all orders for this customer

.coffees(): returns unique coffees ordered

.create_order(coffee, price): creates new order

 Order

customer, coffee, price (1.0 ≤ price ≤ 10.0, immutable)

Links customers and coffees

Stored in Order.all

 Example Usage
from customer import Customer
from coffee import Coffee
from order import Order

moha = Customer("Moha")
latte = Coffee("Latte")

order = Order(moha, latte, 5.0)
print(moha.orders())        # [Order object]
print(latte.customers())    # [Customer object]
print(latte.average_price()) # 5.0

 Tools & Technologies

 Python 3.10+

 Pytest (testing)

 ipdb (debugging)

 pip / pipenv (dependencies)
