class Product:
    def __init__(self, id, name, description, price, stock, categoryid, createdAt, updatedAt, isActive=True):
        self.id = id
        self.name = name
        self.description = description
        self.price = price
        self.stock = stock
        self.categoryid = categoryid
        self.createdAt = createdAt
        self.updatedAt = updatedAt
        self.isActive = isActive

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, price):
        if price <= 0:
            raise ValueError("Price must be greater than 0.")
        self.__price = price

    @property
    def stock(self):
        return self.__stock

    @stock.setter
    def stock(self, stock):
        if stock < 0:
            raise ValueError("Stock cannot be negative.")
        self.__stock = stock

    def toDict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "stock": self.stock,
            "categoryid": self.categoryid,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "isActive": self.isActive
        }