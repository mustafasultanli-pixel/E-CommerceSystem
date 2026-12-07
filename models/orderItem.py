class OrderItem:
    def __init__(self, productid, productName, unitPrice, quantity):
        self.productid = productid
        self.productName = productName
        self.unitPrice = unitPrice
        self.quantity = quantity

    @property
    def subtotal(self):
        return self.unitPrice * self.quantity

    def toDict(self):
        return {
            "productid": self.productid,
            "productName": self.productName,
            "unitPrice": self.unitPrice,
            "quantity": self.quantity,
            "subtotal": self.subtotal
        }