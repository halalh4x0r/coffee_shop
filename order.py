class Order:
    all = []

    def __init__(self, customer, coffee, price):
        self.customer = customer
        self.coffee = coffee
        if isinstance(price, float) and 1.0 <= price <= 10.0:
            self._price = price
        else:
            raise Exception("Price must be a float between 1.0 and 10.0.")
        Order.all.append(self)

    @property
    def price(self):
        return self._price
