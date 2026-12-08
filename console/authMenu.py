from services.authService import AuthService
from exceptions.customExceptions import EcommerceError
from console.consoleUtils import getText, showTitle
from getpass import getpass


def authMenu():
    authService = AuthService()

    while True:
        showTitle("E-COMMERCE SYSTEM")

        print("1. Register")
        print("2. Login")
        print("0. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                name = getText("Name: ")
                surname = getText("Surname: ")
                email = getText("Email: ")
                password = getpass("Password: ")
                confirmPassword = getpass("Confirm password: ")

                authService.register(
                    name, surname, email, password, confirmPassword
                )

                print("Registration successful!")

            elif choice == "2":
                email = getText("Email: ")
                password = getpass("Password: ")

                user = authService.login(email, password)

                print("Login successful!")
                print("Welcome,", user.getFullname())

                return user

            elif choice == "0":
                return None

            else:
                print("Invalid option.")

        except EcommerceError as e:
            print(e)