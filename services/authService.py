from models.admin import Admin
from models.customer import Customer
from repositories.jsonRepo import JsonRepository
from utils.validators import validateName, validateEmail, validatePassword, validateConfirmPassword
from exceptions.customExceptions import DuplicateEmailError, InvalidCredentialsError, PermissionDeniedError


class AuthService:
    def __init__(self):
        self.userRepo = JsonRepository("database/users.json")

    def register(self, name, surname, email, password, confirmPassword):
        validateName(name)
        validateName(surname)
        validateEmail(email)
        validatePassword(password)
        validateConfirmPassword(password, confirmPassword)

        email = email.lower()
        users = self.userRepo.getAll()

        for user in users:
            if user["email"].lower() == email:
                raise DuplicateEmailError("Email is already registered.")

        customer = Customer(None, name, surname, email, password, "customer", None)

        while self.userRepo.getById(customer.id) is not None:
            from utils.helpers import generateId
            customer.id = generateId()

        self.userRepo.add(customer.toDict())

        return customer

    def login(self, email, password):
        users = self.userRepo.getAll()

        for data in users:
            if data["email"].lower() == email.lower():

                if data["role"] == "admin":
                    user = Admin.fromDict(data)
                else:
                    user = Customer.fromDict(data)

                if not user.checkPassword(password):
                    raise InvalidCredentialsError("Incorrect password.")

                if user.isBlocked:
                    raise PermissionDeniedError("Your account is blocked.")

                return user

        raise InvalidCredentialsError("Email not found.")