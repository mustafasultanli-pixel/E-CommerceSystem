class Product:
    def __init__(self, id, name, description, price, stock, categoryid, createdAt, updatedAt, isActive=True):
        self.id = id
        self.name = name
        self.description = description
        self.setPrice(price)
        self.setStock(stock)
        self.categoryid = categoryid
        self.createdAt = createdAt
        self.updatedAt = updatedAt
        self.isActive = isActive

    def getPrice(self):
        return self.__price

    def setPrice(self, price):
        if price <= 0:
            raise ValueError("Price must be greater than 0.")
        self.__price = price

    def getStock(self):
        return self.__stock

    def setStock(self, stock):
        if stock < 0:
            raise ValueError("Stock cannot be negative.")
        self.__stock = stock

    def toDict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.__price,
            "stock": self.__stock,
            "categoryid": self.categoryid,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "isActive": self.isActive
        }