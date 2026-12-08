from models.product import Product
from repositories.jsonRepo import JsonRepository
from utils.helpers import generateId, getDate
from utils.validators import validateProductName, validateDescription, validatePrice, validateStock
from exceptions.customExceptions import ProductNotFoundError, CategoryNotFoundError, PermissionDeniedError, ValidationError


class ProductService:
    def __init__(self):
        self.productRepo = JsonRepository("database/products.json")
        self.categoryRepo = JsonRepository("database/categories.json")

    def checkAdmin(self, user):
        if user.role != "admin" or user.isBlocked:
            raise PermissionDeniedError("Only admins can perform this operation.")

    def checkCategory(self, categoryid):
        category = self.categoryRepo.getById(categoryid)

        if category is None or not category["isActive"]:
            raise CategoryNotFoundError("Category not found or inactive.")

    def addProduct(self, user, name, description, price, stock, categoryid):
        self.checkAdmin(user)
        self.checkCategory(categoryid)

        product = Product(None, name, description, price, stock, categoryid, None, None)

        while self.productRepo.getById(product.id) is not None:
            product.id = generateId()

        self.productRepo.add(product.toDict())

        return product

    def getAllProducts(self, user):
        if user.isBlocked:
            raise PermissionDeniedError("Your account is blocked.")

        products = []

        for data in self.productRepo.getAll():
            if user.role == "admin" or data["isActive"]:
                products.append(Product.fromDict(data))

        return products

    def getProduct(self, user, id):
        if user.isBlocked:
            raise PermissionDeniedError("Your account is blocked.")

        data = self.productRepo.getById(id)

        if data is None:
            raise ProductNotFoundError("Product not found.")

        if user.role != "admin" and not data["isActive"]:
            raise ProductNotFoundError("Product is not available.")

        return Product.fromDict(data)

    def updateProduct(self, user, id, name, description, price, stock, categoryid):
        self.checkAdmin(user)
        self.checkCategory(categoryid)

        product = self.getProduct(user, id)

        validateProductName(name)
        validateDescription(description)
        validatePrice(price)
        validateStock(stock)

        product.name = name.strip()
        product.description = description.strip()
        product.price = price
        product.stock = stock
        product.categoryid = categoryid
        product.updatedAt = getDate()

        self.productRepo.update(id, product.toDict())

        return product

    def deleteProduct(self, user, id):
        self.checkAdmin(user)

        product = self.getProduct(user, id)
        product.isActive = False
        product.updatedAt = getDate()

        self.productRepo.update(id, product.toDict())

    def searchProducts(self, user, search):
        results = []
        search = search.strip().lower()

        if not search:
            raise ValidationError("Search cannot be empty.")

        for product in self.getAllProducts(user):
            category = self.categoryRepo.getById(product.categoryid)

            if search in product.name.lower() or search == product.id:
                results.append(product)

            elif category is not None and search in category["name"].lower():
                results.append(product)

        return results

    def filterProducts(self, user, categoryid=None, minPrice=None,
                       maxPrice=None, availableOnly=False, sort=None):

        if minPrice is not None:
            if minPrice != 0:
                validatePrice(minPrice)

        if maxPrice is not None:
            if maxPrice != 0:
                validatePrice(maxPrice)

        if minPrice is not None and maxPrice is not None:
            if minPrice > maxPrice:
                raise ValidationError("Minimum price cannot exceed maximum price.")

        if categoryid is not None:
            self.checkCategory(categoryid)

        results = []

        for product in self.getAllProducts(user):

            if categoryid is not None and product.categoryid != categoryid:
                continue

            if minPrice is not None and product.price < minPrice:
                continue

            if maxPrice is not None and product.price > maxPrice:
                continue

            if availableOnly and product.stock == 0:
                continue

            results.append(product)

        if sort == "asc":
            results.sort(key=lambda product: product.price)

        elif sort == "desc":
            results.sort(key=lambda product: product.price, reverse=True)

        return results