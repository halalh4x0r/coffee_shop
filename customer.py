class Customer:
    all = []

    def __init__(self, name):
        # Validate name length
        if not isinstance(name, str) or not (1 <= len(name) <= 15):
            raise Exception("Customer name must be between 1 and 15 characters.")
        self._name = name
        Customer.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
     if not isinstance(value, str) or len(value) < 1 or len(value) > 15:
        raise Exception("Name must be a string between 1 and 15 characters.")
     self._name = value

    # Relationship methods
    def orders(self):
        from order import Order
        return [order for order in Order.all if order.customer == self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee, price):
        from order import Order
        return Order(self, coffee, price)
