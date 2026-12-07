from models.user import User


class Admin(User):
    def __init__(self, id, name, surname, email, password, role, createdAt, isBlocked=False):
        super().__init__(id, name, surname, email, password, role, createdAt, isBlocked)

    def getDashboard(self):
        return "Admin Dashboard"

    def addProduct(self):
        pass

    def updateProduct(self):
        pass

    def deleteProduct(self):
        pass

    def manageOrders(self):
        pass

    def manageUsers(self):
        pass