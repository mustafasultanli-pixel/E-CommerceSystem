from models.user import User
from models.cart import Cart


class Customer(User):
    def __init__(self, id, name, surname, email, password, role, createdAt, isBlocked=False):
        super().__init__(id, name, surname, email, password, role, createdAt, isBlocked)
        self.cart = Cart(self.id)

    def getDashboard(self):
        return "Customer Dashboard"

    def viewProducts(self):
        pass

    def searchProducts(self):
        pass

    def addToCart(self, product, quantity):
        self.cart.addItem(product, quantity)

    def removeFromCart(self, productid):
        self.cart.removeItem(productid)

    def checkout(self):
        pass

    def viewOrders(self):
        pass