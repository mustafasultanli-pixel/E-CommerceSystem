from models.order import Order
from models.orderItem import OrderItem
from models.cart import Cart
from models.product import Product
from services.cartService import CartService
from repositories.jsonRepo import JsonRepository
from utils.helpers import generateId, getDate
from utils.validators import validateShippingAddress, validateStockAvailability
from exceptions.customExceptions import (
    EmptyCartError,
    OrderNotFoundError,
    ProductNotFoundError,
    PermissionDeniedError,
    ValidationError
)


class OrderService:
    def __init__(self):
        self.orderRepo = JsonRepository("database/orders.json")
        self.productRepo = JsonRepository("database/products.json")
        self.cartService = CartService()

    def checkAdmin(self, user):
        if user.role != "admin" or user.isBlocked:
            raise PermissionDeniedError("Only admins can perform this operation.")

    def checkout(self, user, shippingAddress):
        self.cartService.checkCustomer(user)
        validateShippingAddress(shippingAddress)

        cart = Cart(user.id)

        # Load every saved item without skipping unavailable products
        for data in self.cartService.cartRepo.getAll():
            if data["customerid"] == user.id:
                for item in data["items"]:
                    product = self.cartService.productService.getProduct(
                        user, item["productid"]
                    )
                    cart.addItem(product, item["quantity"])
                break

        if not cart.items:
            raise EmptyCartError("Your cart is empty.")

        orderItems = []
        products = self.productRepo.getAll()

        for item in cart.items:
            product = item.product

            validateStockAvailability(item.quantity, product.stock)

            orderItem = OrderItem(
                product.id,
                product.name,
                product.price,
                item.quantity
            )

            orderItems.append(orderItem)

        order = Order(None, user.id, orderItems, None, shippingAddress)

        while self.orderRepo.getById(order.id) is not None:
            order.id = generateId()

        # Reduce stock only after validating all items
        for item in orderItems:
            for product in products:
                if product["id"] == item.productid:
                    product["stock"] -= item.quantity
                    product["updatedAt"] = getDate()
                    break

        self.productRepo.write(products)
        self.orderRepo.add(order.toDict())

        cart.clearCart()
        self.cartService.saveCart(user, cart)
        user.cart = cart

        return order

    def getAllOrders(self, user):
        if user.isBlocked:
            raise PermissionDeniedError("Your account is blocked.")

        orders = []

        for data in self.orderRepo.getAll():
            if user.role == "admin" or data["customerid"] == user.id:
                orders.append(Order.fromDict(data))

        return orders

    def getOrder(self, user, id):
        for order in self.getAllOrders(user):
            if order.id == id:
                return order

        raise OrderNotFoundError("Order not found.")

    def filterOrders(self, user, status):
        results = []

        for order in self.getAllOrders(user):
            if order.status == status:
                results.append(order)

        return results

    def updateOrderStatus(self, user, id, newStatus):
        self.checkAdmin(user)

        if newStatus == "Cancelled":
            return self.cancelOrder(user, id)

        order = self.getOrder(user, id)

        order.changeStatus(newStatus)

        self.orderRepo.update(id, order.toDict())

        return order

    def cancelOrder(self, user, id):
        order = self.getOrder(user, id)

        if user.role != "admin":
            if not order.canCustomerCancel():
                raise ValidationError("This order cannot be cancelled.")

        order.changeStatus("Cancelled")

        products = self.productRepo.getAll()

        for item in order.items:
            found = False

            for product in products:
                if product["id"] == item.productid:
                    product["stock"] += item.quantity
                    product["updatedAt"] = getDate()
                    found = True
                    break

            if not found:
                raise ProductNotFoundError("Ordered product not found.")

        self.productRepo.write(products)
        self.orderRepo.update(id, order.toDict())

        return order