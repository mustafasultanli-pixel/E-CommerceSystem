from utils.setupData import setupData
from console.authMenu import authMenu
from console.adminMenu import adminMenu
from console.customerMenu import customerMenu
from exceptions.customExceptions import EcommerceError


def main():
    while True:
        try:
            setupData()
            break
        except EcommerceError as e:
            print(e)

    print("1. Console Application")
    print("2. Web Application")

    choice = input("Choose: ")

    if choice == "2":
        from ui.webUI import WebUI
        WebUI().launch()
        return

    while True:
        user = authMenu()

        if user is None:
            print("Goodbye!")
            break

        if user.role == "admin":
            adminMenu(user)

        elif user.role == "customer":
            customerMenu(user)


main()