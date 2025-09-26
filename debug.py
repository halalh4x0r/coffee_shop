import ipdb
from customer import Customer
from coffee import Coffee
from order import Order

#  Create some test data
alice = Customer("Alice")
bob = Customer("Bob")

latte = Coffee("Latte")
espresso = Coffee("Espresso")

order1 = Order(alice, latte, 5.0)
order2 = Order(alice, espresso, 6.0)
order3 = Order(bob, latte, 4.5)

# Explore relationships
print("\n=== Customers ===")
print(Customer.all)

print("\n=== Coffees ===")
print(Coffee.all)

print("\n=== Orders ===")
print(Order.all)

print("\n=== Alice’s Orders ===")
print(alice.orders())

print("\n=== Latte’s Customers ===")
print(latte.customers())

print("\n=== Latte Average Price ===")
print(latte.average_price())

#  Drop into interactive debugger
print("\n>>> Dropping into ipdb shell... type `exit` to quit")
ipdb.set_trace()
