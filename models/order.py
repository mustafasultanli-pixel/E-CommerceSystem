from utils.helpers import generateId, getDate
from utils.validators import validateOrderStatus, validateShippingAddress
from exceptions.customExceptions import ValidationError
from models.orderItem import OrderItem


class Order:

    transitions = {
        "Pending": ["Confirmed", "Cancelled"],
        "Confirmed": ["Processing", "Cancelled"],
        "Processing": ["Shipped", "Cancelled"],
        "Shipped": ["Delivered"],
        "Delivered": [],
        "Cancelled": []
    }

    def __init__(self, id, customerid, items, orderDate, shippingAddress, status="Pending"):
        validateOrderStatus(status)
        validateShippingAddress(shippingAddress)

        self.id = id or generateId()
        self.customerid = customerid
        self.items = items
        self.orderDate = orderDate or getDate()
        self.shippingAddress = shippingAddress
        self.status = status

    @property
    def totalPrice(self):
        total = 0

        for item in self.items:
            total += item.subtotal

        return total

    def changeStatus(self, newStatus):
        validateOrderStatus(newStatus)

        if newStatus not in self.transitions[self.status]:
            raise ValidationError("Invalid status transition.")

        self.status = newStatus

    def canCustomerCancel(self):
        return self.status in ["Pending", "Confirmed"]

    def toDict(self):
        items = []

        for item in self.items:
            items.append(item.toDict())

        return {
            "id": self.id,
            "customerid": self.customerid,
            "items": items,
            "totalPrice": self.totalPrice,
            "orderDate": self.orderDate,
            "shippingAddress": self.shippingAddress,
            "status": self.status
        }

    @classmethod
    def fromDict(cls, data):
        items = []

        for item in data["items"]:
            items.append(OrderItem.fromDict(item))

        return cls(
            data["id"],
            data["customerid"],
            items,
            data["orderDate"],
            data["shippingAddress"],
            data["status"]
        )