import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from coffee import Coffee
from customer import Customer

def test_coffee_name_validation():
    with pytest.raises(Exception):
        Coffee("a")  # too short
    with pytest.raises(Exception):
        Coffee(123)  # not string

def test_coffee_name_immutable():
    c = Coffee("Latte")
    with pytest.raises(Exception):
        c.name = "Espresso"

def test_coffee_relationships():
    coffee = Coffee("Mocha")
    cust1 = Customer("Ali")
    cust2 = Customer("Moha")

    cust1.create_order(coffee, 3.0)
    cust2.create_order(coffee, 5.0)

    assert len(coffee.orders()) == 2
    assert cust1 in coffee.customers()
    assert cust2 in coffee.customers()

def test_coffee_aggregate_methods():
    coffee = Coffee("Americano")
    c1 = Customer("John")
    c2 = Customer("Jane")

    c1.create_order(coffee, 4.0)
    c2.create_order(coffee, 6.0)

    assert coffee.num_orders() == 2
    assert round(coffee.average_price(), 2) == 5.0
