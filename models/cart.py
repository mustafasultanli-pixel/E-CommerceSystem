from models.cartItem import CartItem


class Cart:
    def __init__(self, customerid):
        self.customerid = customerid
        self.items = []

    def addItem(self, product, quantity):
        if not product.isActive:
            raise ValueError("Product is not active.")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")

        for item in self.items:
            if item.product.id == product.id:
                item.quantity += quantity
                return

        self.items.append(CartItem(product, quantity))

    def removeItem(self, productid):
        for item in self.items:
            if item.product.id == productid:
                self.items.remove(item)
                return

        raise ValueError("Product not found in cart.")

    def updateQuantity(self, productid, quantity):
        for item in self.items:
            if item.product.id == productid:
                if quantity == 0:
                    self.items.remove(item)
                else:
                    item.quantity = quantity
                return

        raise ValueError("Product not found in cart.")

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