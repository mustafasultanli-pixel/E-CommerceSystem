from models.cart import Cart
from services.productService import ProductService
from repositories.jsonRepo import JsonRepository
from exceptions.customExceptions import PermissionDeniedError
from exceptions.customExceptions import InsufficientStockError
from exceptions.customExceptions import ProductNotFoundError


class CartService:
    def __init__(self):
        self.cartRepo = JsonRepository("database/carts.json")
        self.productService = ProductService()

    def checkCustomer(self, user):
        if user.role != "customer" or user.isBlocked:
            raise PermissionDeniedError("Only customers can access shopping carts.")

    def getCart(self, user):
        self.checkCustomer(user)

        cart = Cart(user.id)
        carts = self.cartRepo.getAll()

        for data in carts:
            if data["customerid"] == user.id:

                for item in data["items"]:
                    try:
                        product = self.productService.getProduct(
                            user, item["productid"]
                        )

                        cart.addItem(product, item["quantity"])

                    except (ProductNotFoundError, InsufficientStockError):
                        print("A saved cart item is no longer available.")

                break

        user.cart = cart

        return cart

    def saveCart(self, user, cart):
        self.checkCustomer(user)

        if cart.customerid != user.id:
            raise PermissionDeniedError("This is not your cart.")

        carts = self.cartRepo.getAll()

        for i in range(len(carts)):
            if carts[i]["customerid"] == user.id:
                carts[i] = cart.toDict()
                self.cartRepo.write(carts)
                return

        carts.append(cart.toDict())
        self.cartRepo.write(carts)

    def addToCart(self, user, productid, quantity):
        cart = self.getCart(user)
        product = self.productService.getProduct(user, productid)

        cart.addItem(product, quantity)

        self.saveCart(user, cart)

        return cart

    def removeFromCart(self, user, productid):
        cart = self.getCart(user)

        cart.removeItem(productid)

        self.saveCart(user, cart)

        return cart

    def updateQuantity(self, user, productid, quantity):
        cart = self.getCart(user)

        cart.updateQuantity(productid, quantity)

        self.saveCart(user, cart)

        return cart

    def clearCart(self, user):
        cart = self.getCart(user)

        cart.clearCart()

        self.saveCart(user, cart)

    def getTotal(self, user):
        cart = self.getCart(user)

        return cart.getTotal()