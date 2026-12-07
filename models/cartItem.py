from utils.validators import validateQuantity, validateStockAvailability


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, quantity):
        validateQuantity(quantity)
        validateStockAvailability(quantity, self.product.stock)
        self.__quantity = quantity

    def getSubtotal(self):
        return self.product.price * self.quantity

    def toDict(self):
        return {
            "productid": self.product.id,
            "quantity": self.quantity
        }

    @classmethod
    def fromDict(cls, data, product):
        return cls(
            product,
            data["quantity"]
        )