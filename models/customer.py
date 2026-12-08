from models.user import User
from models.cart import Cart


class Customer(User):
    def __init__(self, id, name, surname, email, password, role, createdAt, isBlocked=False):
        super().__init__(id, name, surname, email, password, role, createdAt, isBlocked)
        self.cart = Cart(self.id)

    def getDashboard(self):
        return "Customer Dashboard"

    def viewProducts(self, productService):
        return productService.getAllProducts(self)

    def searchProducts(self, productService, search):
        return productService.searchProducts(self, search)

    def addToCart(self, cartService, productid, quantity):
        return cartService.addToCart(self, productid, quantity)

    def removeFromCart(self, cartService, productid):
        return cartService.removeFromCart(self, productid)

    def checkout(self, orderService, shippingAddress):
        return orderService.checkout(self, shippingAddress)

    def viewOrders(self, orderService):
        return orderService.getAllOrders(self)