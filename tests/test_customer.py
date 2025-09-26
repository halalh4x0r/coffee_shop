import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from customer import Customer
from coffee import Coffee

def test_customer_name_validation():
    # Must be string between 1 and 15 chars
    with pytest.raises(Exception):
        Customer("")  # too short
    with pytest.raises(Exception):
        Customer("a" * 16)  # too long
    with pytest.raises(Exception):
        Customer(123)  # not string

def test_customer_name_can_change():
    c = Customer("Moha")
    c.name = "Ali"
    assert c.name == "Ali"

def test_customer_relationships():
    c = Customer("Moha")
    coffee1 = Coffee("Latte")
    coffee2 = Coffee("Espresso")

    o1 = c.create_order(coffee1, 5.0)
    o2 = c.create_order(coffee2, 6.0)

    orders = c.orders()
    coffees = c.coffees()

    assert len(orders) == 2
    assert coffee1 in coffees
    assert coffee2 in coffees

def test_create_order_links_customer_and_coffee():
    c = Customer("TestUser")
    coffee = Coffee("Cappuccino")
    o = c.create_order(coffee, 4.5)

    assert o in c.orders()
    assert o in coffee.orders()
