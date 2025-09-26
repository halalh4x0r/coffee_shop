import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_order_price_validation():
    c = Customer("Ali")
    coffee = Coffee("Latte")

    with pytest.raises(Exception):
        Order(c, coffee, 0.5)  # too low
    with pytest.raises(Exception):
        Order(c, coffee, 15.0)  # too high
    with pytest.raises(Exception):
        Order(c, coffee, "ten")  # not float

def test_order_links_customer_and_coffee():
    c = Customer("Ali")
    coffee = Coffee("Latte")
    o = Order(c, coffee, 5.5)

    assert o.customer == c
    assert o.coffee == coffee
    assert o.price == 5.5

def test_price_immutable():
    c = Customer("Moha")
    coffee = Coffee("Espresso")
    o = Order(c, coffee, 3.5)

    with pytest.raises(Exception):
        o.price = 7.0
