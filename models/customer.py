from user import User

class Customer(User):
    def __init__(self, id, name, surname, email, password, role, createdAt):
        super().__init__(id, name, surname, email, password, role, createdAt)

    # def viewProducts(self, product):
    # def searchProducts()
    # def addToCart()
    # def removeFromCart()
    # def checkout()
    # def viewOrders()