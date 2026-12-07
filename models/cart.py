from models.cartItem import CartItem
from utils.validators import validateQuantity, validateStock
from exceptions.customExceptions import ProductNotFoundError, ValidationError


class Cart:
    def __init__(self, customerid):
        self.customerid = customerid
        self.items = []

    def findItem(self, productid):
        for item in self.items:
            if item.product.id == productid:
                return item

        return None

    def addItem(self, product, quantity):
        validateQuantity(quantity)

        if not product.isActive:
            raise ValidationError("Product is not active.")

        item = self.findItem(product.id)

        if item is not None:
            item.product = product
            item.quantity += quantity
        else:
            self.items.append(CartItem(product, quantity))

    def removeItem(self, productid):
        item = self.findItem(productid)

        if item is None:
            raise ProductNotFoundError("Product not found in cart.")

        self.items.remove(item)

    def updateQuantity(self, productid, quantity):
        validateStock(quantity)

        item = self.findItem(productid)

        if item is None:
            raise ProductNotFoundError("Product not found in cart.")

        if quantity == 0:
            self.items.remove(item)
        else:
            item.quantity = quantity

    def clearCart(self):
        self.items.clear()

    def getTotal(self):
        total = 0

        for item in self.items:
            total += item.getSubtotal()

        return total

    def toDict(self):
        items = []

        for item in self.items:
            items.append(item.toDict())

        return {
            "customerid": self.customerid,
            "items": items
        }

    @classmethod
    def fromDict(cls, data, products):
        cart = cls(data["customerid"])

        for item in data["items"]:
            for product in products:
                if product.id == item["productid"]:
                    cart.items.append(CartItem.fromDict(item, product))
                    break

        return cart