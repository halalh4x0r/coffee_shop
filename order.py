class Order:
    all = []

    def __init__(self, customer, coffee, price):
        # Type validation
        from customer import Customer
        from coffee import Coffee

        if not isinstance(customer, Customer):
            raise Exception("customer must be a Customer instance.")
        if not isinstance(coffee, Coffee):
            raise Exception("coffee must be a Coffee instance.")
        if not isinstance(price, (int, float)):
            raise Exception("price must be a number.")

        # Price validation
        if not (1.0 <= price <= 10.0):
            raise Exception("Price must be between 1.0 and 10.0.")

        self._customer = customer
        self._coffee = coffee
        self._price = price

        Order.all.append(self)

    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, value):
        raise Exception("Order customer cannot be changed.")

    @property
    def coffee(self):
        return self._coffee

    @coffee.setter
    def coffee(self, value):
        raise Exception("Order coffee cannot be changed.")

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        raise Exception("Order price cannot be changed after creation.")
