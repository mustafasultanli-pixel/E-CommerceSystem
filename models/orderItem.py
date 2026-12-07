from utils.validators import validatePrice, validateQuantity


class OrderItem:
    def __init__(self, productid, productName, unitPrice, quantity):
        validatePrice(unitPrice)
        validateQuantity(quantity)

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

    @classmethod
    def fromDict(cls, data):
        return cls(
            data["productid"],
            data["productName"],
            data["unitPrice"],
            data["quantity"]
        )