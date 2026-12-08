from models.category import Category
from repositories.jsonRepo import JsonRepository
from utils.helpers import generateId
from utils.validators import validateName, validateDescription
from exceptions.customExceptions import ValidationError, CategoryNotFoundError, PermissionDeniedError


class CategoryService:
    def __init__(self):
        self.categoryRepo = JsonRepository("database/categories.json")
        self.productRepo = JsonRepository("database/products.json")

    def checkAdmin(self, user):
        if user.role != "admin" or user.isBlocked:
            raise PermissionDeniedError("Only admins can perform this operation.")

    def addCategory(self, user, name, description):
        self.checkAdmin(user)
        validateName(name)
        validateDescription(description)

        categories = self.categoryRepo.getAll()

        for category in categories:
            if category["name"].lower() == name.strip().lower():
                raise ValidationError("Category already exists.")

        category = Category(None, name.strip(), description.strip())

        while self.categoryRepo.getById(category.id) is not None:
            category.id = generateId()

        self.categoryRepo.add(category.toDict())

        return category

    def getAllCategories(self, user):
        categories = []

        for data in self.categoryRepo.getAll():
            if user.role == "admin" or data["isActive"]:
                categories.append(Category.fromDict(data))

        return categories

    def updateCategory(self, user, id, name, description):
        self.checkAdmin(user)
        validateName(name)
        validateDescription(description)

        data = self.categoryRepo.getById(id)

        if data is None:
            raise CategoryNotFoundError("Category not found.")

        for category in self.categoryRepo.getAll():
            if category["id"] != id:
                if category["name"].lower() == name.strip().lower():
                    raise ValidationError("Category already exists.")

        category = Category.fromDict(data)

        category.name = name.strip()
        category.description = description.strip()

        self.categoryRepo.update(id, category.toDict())

        return category

    def deleteCategory(self, user, id):
        self.checkAdmin(user)

        data = self.categoryRepo.getById(id)

        if data is None:
            raise CategoryNotFoundError("Category not found.")

        for product in self.productRepo.getAll():
            if product["categoryid"] == id:
                raise ValidationError("Category contains products.")

        category = Category.fromDict(data)
        category.isActive = False

        self.categoryRepo.update(id, category.toDict())

    def searchCategory(self, user, search):
        validateName(search)

        results = []

        for category in self.getAllCategories(user):
            if search.lower() in category.name.lower() or search == category.id:
                results.append(category)

        return results