class Coffee:
    all = []

    def __init__(self, name):
        # validate name length
        if not isinstance(name, str) or len(name) < 3:
            raise Exception("Coffee name must be at least 3 characters long.")
        self._name = name
        Coffee.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        raise Exception("Coffee name cannot be changed after creation.")

    # Relationship methods
    def orders(self):
        from order import Order
        return [order for order in Order.all if order.coffee == self]

    def customers(self):
        # Unique customers from orders
        return list({order.customer for order in self.orders()})

    # Stats methods
    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        orders = self.orders()
        if len(orders) == 0:
            return 0
        total = sum(order.price for order in orders)
        return total / len(orders)
