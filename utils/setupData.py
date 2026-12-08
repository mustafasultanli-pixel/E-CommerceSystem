from getpass import getpass
from models.admin import Admin
from repositories.jsonRepo import JsonRepository
from services.categoryService import CategoryService
from services.productService import ProductService
from utils.validators import validateEmail, validatePassword


def setupData():
    userRepo = JsonRepository("database/users.json")
    categoryRepo = JsonRepository("database/categories.json")
    productRepo = JsonRepository("database/products.json")

    categoryService = CategoryService()
    productService = ProductService()

    admin = None

    for user in userRepo.getAll():
        if user["role"] == "admin":
            admin = Admin.fromDict(user)
            break

    if admin is None:
        print("Create initial Admin account")

        email = input("Admin email: ").strip().lower()
        password = getpass("Admin password: ")

        validateEmail(email)
        validatePassword(password)

        admin = Admin(None, "System", "Admin", email, password, "admin", None)

        userRepo.add(admin.toDict())

    if not categoryRepo.getAll():
        categoryService.addCategory(admin, "Electronics", "Electronic devices")
        categoryService.addCategory(admin, "Clothing", "Clothes and shoes")
        categoryService.addCategory(admin, "Books", "Different types of books")
        categoryService.addCategory(admin, "Home & Kitchen", "Products for home")
        categoryService.addCategory(admin, "Accessories", "Personal accessories")

    if not productRepo.getAll():
        for category in categoryService.getAllCategories(admin):

            if category.name == "Electronics":
                productService.addProduct(admin, "Laptop", "Gaming laptop", 1500, 10, category.id)
                productService.addProduct(admin, "Mouse", "Wireless mouse", 30, 25, category.id)
                productService.addProduct(admin, "Keyboard", "Mechanical keyboard", 80, 15, category.id)

            elif category.name == "Clothing":
                productService.addProduct(admin, "T-Shirt", "Cotton shirt", 25, 30, category.id)
                productService.addProduct(admin, "Jeans", "Blue jeans", 60, 20, category.id)
                productService.addProduct(admin, "Jacket", "Winter jacket", 120, 10, category.id)

            elif category.name == "Books":
                productService.addProduct(admin, "Python Basics", "Programming book", 35, 20, category.id)
                productService.addProduct(admin, "History Book", "World history", 25, 15, category.id)
                productService.addProduct(admin, "Math Book", "Mathematics textbook", 40, 12, category.id)

            elif category.name == "Home & Kitchen":
                productService.addProduct(admin, "Kettle", "Electric kettle", 45, 15, category.id)
                productService.addProduct(admin, "Blender", "Kitchen blender", 90, 8, category.id)
                productService.addProduct(admin, "Lamp", "Desk lamp", 35, 20, category.id)

            elif category.name == "Accessories":
                productService.addProduct(admin, "Watch", "Classic watch", 100, 10, category.id)
                productService.addProduct(admin, "Backpack", "Black backpack", 50, 25, category.id)
                productService.addProduct(admin, "Wallet", "Leather wallet", 20, 30, category.id)