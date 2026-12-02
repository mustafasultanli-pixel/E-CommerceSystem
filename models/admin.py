from user import User

class Admin(User):
    def __init__(self, id, name, surname, email, password, role, createdAt):
        super().__init__(id, name, surname, email, password, role, createdAt)
        self.products = []
        self.user = []

    def addProduct(self, product):
        self.product.append(product)
        
    def updateProduct(self, productId, updateData):
        for product in self.products:
            if product.get("id") == productId:
                product.update(updateData)
                return product
    def deleteProduct(self, product):
        self.product.remove(product)
        return product
        
    def manageOrders():
        pass
    def manageUsers():
        pass