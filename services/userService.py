from models.customer import Customer
from repositories.jsonRepo import JsonRepository
from utils.validators import validateName, validateEmail
from exceptions.customExceptions import UserNotFoundError, PermissionDeniedError


class UserService:
    def __init__(self):
        self.userRepo = JsonRepository("database/users.json")
        self.productRepo = JsonRepository("database/products.json")
        self.orderRepo = JsonRepository("database/orders.json")

    def checkAdmin(self, user):
        if user.role != "admin" or user.isBlocked:
            raise PermissionDeniedError("Only admins can perform this operation.")

    def checkCustomer(self, user):
        if user.role != "customer" or user.isBlocked:
            raise PermissionDeniedError("Only customers can perform this operation.")

    def getAllCustomers(self, user):
        self.checkAdmin(user)

        customers = []

        for data in self.userRepo.getAll():
            if data["role"] == "customer":
                customers.append(Customer.fromDict(data))

        return customers

    def getCustomer(self, user, id):
        self.checkAdmin(user)

        data = self.userRepo.getById(id)

        if data is None or data["role"] != "customer":
            raise UserNotFoundError("Customer not found.")

        return Customer.fromDict(data)

    def searchByEmail(self, user, email):
        self.checkAdmin(user)
        validateEmail(email)

        for customer in self.getAllCustomers(user):
            if customer.email.lower() == email.lower():
                return customer

        raise UserNotFoundError("Customer not found.")

    def getCustomerOrders(self, user, id):
        customer = self.getCustomer(user, id)
        orders = []

        for order in self.orderRepo.getAll():
            if order["customerid"] == customer.id:
                orders.append(order)

        return orders

    def blockCustomer(self, user, id):
        customer = self.getCustomer(user, id)
        customer.isBlocked = True

        self.userRepo.update(id, customer.toDict())

    def unblockCustomer(self, user, id):
        customer = self.getCustomer(user, id)
        customer.isBlocked = False

        self.userRepo.update(id, customer.toDict())

    def updateProfile(self, user, name, surname):
        self.checkCustomer(user)

        validateName(name)
        validateName(surname)

        user.name = name.strip()
        user.surname = surname.strip()

        self.userRepo.update(user.id, user.toDict())

        return user

    def changePassword(self, user, oldPassword, newPassword):
        self.checkCustomer(user)

        user.changePassword(oldPassword, newPassword)

        self.userRepo.update(user.id, user.toDict())

    def getStatistics(self, user):
        self.checkAdmin(user)

        products = self.productRepo.getAll()
        orders = self.orderRepo.getAll()
        customers = self.getAllCustomers(user)

        activeProducts = 0
        pendingOrders = 0
        deliveredOrders = 0
        cancelledOrders = 0
        totalRevenue = 0

        for product in products:
            if product["isActive"]:
                activeProducts += 1

        for order in orders:
            if order["status"] == "Pending":
                pendingOrders += 1

            elif order["status"] == "Delivered":
                deliveredOrders += 1
                totalRevenue += order["totalPrice"]

            elif order["status"] == "Cancelled":
                cancelledOrders += 1

        return {
            "Total Products": len(products),
            "Active Products": activeProducts,
            "Total Customers": len(customers),
            "Total Orders": len(orders),
            "Pending Orders": pendingOrders,
            "Delivered Orders": deliveredOrders,
            "Cancelled Orders": cancelledOrders,
            "Total Revenue": totalRevenue
        }