from user import User

class Admin(User):
    def __init__(self, id, name, surname, email, password, role, createdAt):
        super().__init__(id, name, surname, email, password, role, createdAt)

    # def addProduct():
    # def updateProduct():
    # def deleteProduct:
    # def manageOrders():
    # def manageUsers():