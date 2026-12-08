from services.productService import ProductService
from services.categoryService import CategoryService
from services.cartService import CartService
from services.orderService import OrderService
from services.userService import UserService
from exceptions.customExceptions import EcommerceError
from console.consoleUtils import getText, getInt, getFloat, confirm, showTitle
from getpass import getpass


productService = ProductService()
categoryService = CategoryService()
cartService = CartService()
orderService = OrderService()
userService = UserService()


def showProducts(products):
    if not products:
        print("No products found.")

    for product in products:
        print("------------------------------")
        print("ID:", product.id)
        print("Name:", product.name)
        print("Description:", product.description)
        print("Price:", product.price, "AZN")
        print("Stock:", product.stock)
        print("Category ID:", product.categoryid)

        if product.stock == 0:
            print("Out of Stock")


def showCart(cart):
    showTitle("SHOPPING CART")

    if not cart.items:
        print("Your cart is empty.")

    for item in cart.items:
        print("------------------------------")
        print("Product ID:", item.product.id)
        print("Product:", item.product.name)
        print("Price:", item.product.price, "AZN")
        print("Quantity:", item.quantity)
        print("Subtotal:", item.getSubtotal(), "AZN")

    print("Total:", cart.getTotal(), "AZN")


def showOrders(orders):
    if not orders:
        print("No orders found.")

    for order in orders:
        print("------------------------------")
        print("Order ID:", order.id)
        print("Date:", order.orderDate)
        print("Status:", order.status)
        print("Total:", order.totalPrice, "AZN")


def filterMenu(user):
    while True:
        showTitle("FILTER PRODUCTS")

        print("1. Filter by Category")
        print("2. Filter by Price")
        print("3. Available Products")
        print("4. Price: Low to High")
        print("5. Price: High to Low")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                for category in categoryService.getAllCategories(user):
                    print(category.id, "-", category.name)

                id = getText("Category ID: ")

                showProducts(productService.filterProducts(
                    user, categoryid=id
                ))

            elif choice == "2":
                minPrice = getFloat("Minimum price: ")
                maxPrice = getFloat("Maximum price: ")

                showProducts(productService.filterProducts(
                    user, minPrice=minPrice, maxPrice=maxPrice
                ))

            elif choice == "3":
                showProducts(productService.filterProducts(
                    user, availableOnly=True
                ))

            elif choice == "4":
                showProducts(productService.filterProducts(
                    user, sort="asc"
                ))

            elif choice == "5":
                showProducts(productService.filterProducts(
                    user, sort="desc"
                ))

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def cartMenu(user):
    while True:
        showTitle("MY SHOPPING CART")

        print("1. View Cart")
        print("2. Add Product")
        print("3. Update Quantity")
        print("4. Remove Product")
        print("5. Clear Cart")
        print("6. Checkout")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                showCart(cartService.getCart(user))

            elif choice == "2":
                showProducts(user.viewProducts(productService))

                id = getText("Product ID: ")
                quantity = getInt("Quantity: ")

                user.addToCart(cartService, id, quantity)

                print("Product added to cart.")

            elif choice == "3":
                id = getText("Product ID: ")
                quantity = getInt("New quantity: ")

                cartService.updateQuantity(user, id, quantity)

                print("Quantity updated.")

            elif choice == "4":
                id = getText("Product ID: ")

                if confirm("Remove this product?"):
                    user.removeFromCart(cartService, id)
                    print("Product removed.")

            elif choice == "5":
                if confirm("Clear your shopping cart?"):
                    cartService.clearCart(user)
                    print("Cart cleared.")

            elif choice == "6":
                cart = cartService.getCart(user)
                showCart(cart)

                if not cart.items:
                    continue

                address = getText("Shipping address: ")

                if confirm("Confirm your order?"):
                    order = user.checkout(orderService, address)

                    print("Order created successfully.")
                    print("Order ID:", order.id)
                    print("Total:", order.totalPrice, "AZN")

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def ordersMenu(user):
    while True:
        showTitle("MY ORDERS")

        print("1. Show All Orders")
        print("2. View Order Details")
        print("3. Search Order By ID")
        print("4. Filter Orders By Status")
        print("5. Cancel Order")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                showOrders(user.viewOrders(orderService))

            elif choice == "2":
                id = getText("Order ID: ")
                order = orderService.getOrder(user, id)

                showOrders([order])

                print("Shipping address:", order.shippingAddress)

                for item in order.items:
                    print("------------------------------")
                    print("Product:", item.productName)
                    print("Price:", item.unitPrice)
                    print("Quantity:", item.quantity)
                    print("Subtotal:", item.subtotal)

            elif choice == "3":
                id = getText("Order ID: ")
                showOrders([orderService.getOrder(user, id)])

            elif choice == "4":
                print("Pending, Confirmed, Processing")
                print("Shipped, Delivered, Cancelled")

                status = getText("Status: ")

                showOrders(orderService.filterOrders(user, status))

            elif choice == "5":
                id = getText("Order ID: ")

                if confirm("Cancel this order?"):
                    orderService.cancelOrder(user, id)
                    print("Order cancelled successfully.")

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def changePassword(user):
    oldPassword = getpass("Current password: ")
    newPassword = getpass("New password: ")
    confirmPassword = getpass("Confirm new password: ")

    if newPassword != confirmPassword:
        print("Passwords do not match.")
        return

    userService.changePassword(user, oldPassword, newPassword)

    print("Password changed successfully.")


def profileMenu(user):
    while True:
        showTitle("MY PROFILE")

        print("1. View Profile")
        print("2. Update Name")
        print("3. Update Surname")
        print("4. Change Password")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                profile = user.getProfile()

                for key in profile:
                    print(key + ":", profile[key])

            elif choice == "2":
                name = getText("New name: ")

                userService.updateProfile(user, name, user.surname)

                print("Name updated.")

            elif choice == "3":
                surname = getText("New surname: ")

                userService.updateProfile(user, user.name, surname)

                print("Surname updated.")

            elif choice == "4":
                changePassword(user)

            elif choice == "0":
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)


def customerMenu(user):
    while True:
        showTitle(user.getDashboard())

        print("1. Browse Products")
        print("2. Search Products")
        print("3. Filter Products")
        print("4. View Product Details")
        print("5. My Shopping Cart")
        print("6. My Orders")
        print("7. My Profile")
        print("8. Change Password")
        print("0. Logout")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                showProducts(user.viewProducts(productService))

            elif choice == "2":
                search = getText("Search: ")

                showProducts(user.searchProducts(productService, search))

            elif choice == "3":
                filterMenu(user)

            elif choice == "4":
                id = getText("Product ID: ")

                product = productService.getProduct(user, id)

                showProducts([product])

            elif choice == "5":
                cartMenu(user)

            elif choice == "6":
                ordersMenu(user)

            elif choice == "7":
                profileMenu(user)

            elif choice == "8":
                changePassword(user)

            elif choice == "0":
                print("Logged out successfully.")
                return

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)