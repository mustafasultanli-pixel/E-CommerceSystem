from models.user import User


class Admin(User):
    def __init__(self, id, name, surname, email, password, role, createdAt, isBlocked=False):
        super().__init__(id, name, surname, email, password, role, createdAt, isBlocked)

    def getDashboard(self):
        return "Admin Dashboard"

    def addProduct(self, productService, name, description, price, stock, categoryid):
        return productService.addProduct(self, name, description, price, stock, categoryid)

    def updateProduct(self, productService, id, name, description, price, stock, categoryid):
        return productService.updateProduct(self, id, name, description, price, stock, categoryid)

    def deleteProduct(self, productService, id):
        productService.deleteProduct(self, id)

    def manageOrders(self, orderService):
        return orderService.getAllOrders(self)

    def manageUsers(self, userService):
        return userService.getAllCustomers(self)