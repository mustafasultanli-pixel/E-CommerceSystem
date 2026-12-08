from services.productService import ProductService
from services.categoryService import CategoryService
from services.orderService import OrderService
from services.userService import UserService
from exceptions.customExceptions import EcommerceError
from console.consoleUtils import getText, getInt, getFloat, confirm, showTitle


productService = ProductService()
categoryService = CategoryService()
orderService = OrderService()
userService = UserService()


def showProducts(products):
    for product in products:
        print("------------------------------")
        print("ID:", product.id)
        print("Name:", product.name)
        print("Price:", product.price, "AZN")
        print("Stock:", product.stock)
        print("Category ID:", product.categoryid)
        print("Active:", product.isActive)


def showCategories(categories):
    for category in categories:
        print("------------------------------")
        print("ID:", category.id)
        print("Name:", category.name)
        print("Description:", category.description)
        print("Active:", category.isActive)


def showOrders(orders):
    for order in orders:
        print("------------------------------")
        print("Order ID:", order.id)
        print("Customer ID:", order.customerid)
        print("Total:", order.totalPrice, "AZN")
        print("Date:", order.orderDate)
        print("Status:", order.status)


def showCustomers(customers):
    for customer in customers:
        print("------------------------------")
        print("ID:", customer.id)
        print("Name:", customer.getFullname())
        print("Email:", customer.email)
        print("Blocked:", customer.isBlocked)


def manageProducts(user):
    while True:
        showTitle("PRODUCT MANAGEMENT")

        print("1. Add Product")
        print("2. Show All Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Search Product")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1" or choice == "3":
                if choice == "3":
                    id = getText("Product ID: ")

                name = getText("Name: ")
                description = getText("Description: ")
                price = getFloat("Price: ")
                stock = getInt("Stock: ")

                showCategories(categoryService.getAllCategories(user))
                categoryid = getText("Category ID: ")

                if choice == "1":
                    user.addProduct(
                        productService, name, description,
                        price, stock, categoryid
                    )
                    print("Product added successfully.")

                else:
                    user.updateProduct(
                        productService, id, name, description,
                        price, stock, categoryid
                    )
                    print("Product updated successfully.")

            elif choice == "2":
                showProducts(productService.getAllProducts(user))

            elif choice == "4":
                id = getText("Product ID: ")

                if confirm("Delete this product?"):
                    user.deleteProduct(productService, id)
                    print("Product deleted successfully.")

            elif choice == "5":
                search = getText("Search: ")
                showProducts(productService.searchProducts(user, search))

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def manageCategories(user):
    while True:
        showTitle("CATEGORY MANAGEMENT")

        print("1. Add Category")
        print("2. Show All Categories")
        print("3. Update Category")
        print("4. Delete Category")
        print("5. Search Category")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                name = getText("Name: ")
                description = getText("Description: ")

                categoryService.addCategory(user, name, description)
                print("Category added successfully.")

            elif choice == "2":
                showCategories(categoryService.getAllCategories(user))

            elif choice == "3":
                id = getText("Category ID: ")
                name = getText("New name: ")
                description = getText("New description: ")

                categoryService.updateCategory(user, id, name, description)
                print("Category updated successfully.")

            elif choice == "4":
                id = getText("Category ID: ")

                if confirm("Delete this category?"):
                    categoryService.deleteCategory(user, id)
                    print("Category deleted successfully.")

            elif choice == "5":
                search = getText("Search: ")
                showCategories(categoryService.searchCategory(user, search))

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def manageOrders(user):
    while True:
        showTitle("ORDER MANAGEMENT")

        print("1. Show All Orders")
        print("2. Search Order By ID")
        print("3. Filter Orders By Status")
        print("4. View Order Details")
        print("5. Update Order Status")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                showOrders(user.manageOrders(orderService))

            elif choice == "2":
                id = getText("Order ID: ")
                showOrders([orderService.getOrder(user, id)])

            elif choice == "3":
                status = getText("Status: ")
                showOrders(orderService.filterOrders(user, status))

            elif choice == "4":
                id = getText("Order ID: ")
                order = orderService.getOrder(user, id)

                showOrders([order])

                print("Shipping address:", order.shippingAddress)

                for item in order.items:
                    print(item.productName)
                    print("Price:", item.unitPrice)
                    print("Quantity:", item.quantity)
                    print("Subtotal:", item.subtotal)

            elif choice == "5":
                id = getText("Order ID: ")

                print("Pending, Confirmed, Processing")
                print("Shipped, Delivered, Cancelled")

                status = getText("New status: ")

                if confirm("Change order status?"):
                    orderService.updateOrderStatus(user, id, status)
                    print("Status updated successfully.")

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def manageCustomers(user):
    while True:
        showTitle("CUSTOMER MANAGEMENT")

        print("1. Show All Customers")
        print("2. Search Customer By ID")
        print("3. Search Customer By Email")
        print("4. View Customer Orders")
        print("5. Block Customer")
        print("6. Unblock Customer")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                showCustomers(user.manageUsers(userService))

            elif choice == "2":
                id = getText("Customer ID: ")
                showCustomers([userService.getCustomer(user, id)])

            elif choice == "3":
                email = getText("Email: ")
                showCustomers([userService.searchByEmail(user, email)])

            elif choice == "4":
                id = getText("Customer ID: ")

                orders = userService.getCustomerOrders(user, id)

                for order in orders:
                    print("------------------------------")
                    print("Order ID:", order["id"])
                    print("Total:", order["totalPrice"])
                    print("Status:", order["status"])

            elif choice == "5":
                id = getText("Customer ID: ")

                if confirm("Block this customer?"):
                    userService.blockCustomer(user, id)
                    print("Customer blocked.")

            elif choice == "6":
                id = getText("Customer ID: ")
                userService.unblockCustomer(user, id)
                print("Customer unblocked.")

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def adminMenu(user):
    while True:
        showTitle(user.getDashboard())

        print("1. Manage Products")
        print("2. Manage Categories")
        print("3. Manage Orders")
        print("4. Manage Customers")
        print("5. Dashboard Statistics")
        print("0. Logout")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                manageProducts(user)

            elif choice == "2":
                manageCategories(user)

            elif choice == "3":
                manageOrders(user)

            elif choice == "4":
                manageCustomers(user)

            elif choice == "5":
                statistics = userService.getStatistics(user)

                for key in statistics:
                    print(key + ":", statistics[key])

            elif choice == "0":
                print("Logged out successfully.")
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)