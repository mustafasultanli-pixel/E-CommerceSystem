class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")

        if quantity > self.product.stock:
            raise ValueError("Not enough stock.")

        self.__quantity = quantity

    def getSubtotal(self):
        return self.product.price * self.quantity

    def toDict(self):
        return {
            "productid": self.product.id,
            "quantity": self.quantity
        }