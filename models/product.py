from utils.helpers import generateId, getDate
from utils.validators import validateProductName, validateDescription, validatePrice, validateStock


class Product:
    def __init__(self, id, name, description, price, stock, categoryid, createdAt, updatedAt, isActive=True):
        validateProductName(name)
        validateDescription(description)

        self.id = id or generateId()
        self.name = name
        self.description = description
        self.price = price
        self.stock = stock
        self.categoryid = categoryid
        self.createdAt = createdAt or getDate()
        self.updatedAt = updatedAt or self.createdAt
        self.isActive = isActive

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, price):
        validatePrice(price)
        self.__price = price

    @property
    def stock(self):
        return self.__stock

    @stock.setter
    def stock(self, stock):
        validateStock(stock)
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

    @classmethod
    def fromDict(cls, data):
        return cls(
            data["id"],
            data["name"],
            data["description"],
            data["price"],
            data["stock"],
            data["categoryid"],
            data["createdAt"],
            data["updatedAt"],
            data["isActive"]
        )