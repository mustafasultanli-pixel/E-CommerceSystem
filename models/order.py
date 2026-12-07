class Order:
    def __init__(self, id, customerid, items, orderDate, shippingAddress, status="Pending"):
        self.id = id
        self.customerid = customerid
        self.items = items
        self.orderDate = orderDate
        self.shippingAddress = shippingAddress
        self.status = status

    @property
    def totalPrice(self):
        total = 0

        for item in self.items:
            total += item.subtotal

        return total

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