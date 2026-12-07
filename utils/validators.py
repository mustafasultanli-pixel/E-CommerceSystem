from exceptions.customExceptions import ValidationError, InsufficientStockError


def validateNotEmpty(value):
    if not isinstance(value, str) or not value.strip():
        raise ValidationError("Value cannot be empty.")


def validateName(name):
    validateNotEmpty(name)


def validateEmail(email):
    validateNotEmpty(email)

    parts = email.split("@")

    if len(parts) != 2:
        raise ValidationError("Invalid email address.")

    if not parts[0] or "." not in parts[1] or " " in email:
        raise ValidationError("Invalid email address.")


def validatePassword(password):
    if len(password) < 8:
        raise ValidationError("Password must have at least 8 characters.")

    upper = False
    lower = False
    number = False

    for i in password:
        if i.isupper():
            upper = True

        if i.islower():
            lower = True

        if i.isdigit():
            number = True

    if not upper or not lower or not number:
        raise ValidationError("Password must contain uppercase, lowercase and a number.")


def validateConfirmPassword(password, confirmPassword):
    if password != confirmPassword:
        raise ValidationError("Passwords do not match.")


def validateProductName(name):
    validateNotEmpty(name)

    if len(name.strip()) < 3:
        raise ValidationError("Product name must have at least 3 characters.")


def validateDescription(description):
    validateNotEmpty(description)


def validatePositiveNumber(number):
    if type(number) not in (int, float):
        raise ValidationError("Value must be a number.")

    if not number > 0 or number == float("inf"):
        raise ValidationError("Number must be positive and finite.")


def validatePrice(price):
    validatePositiveNumber(price)


def validateStock(stock):
    if type(stock) != int:
        raise ValidationError("Stock must be an integer.")

    if stock < 0:
        raise ValidationError("Stock cannot be negative.")


def validateQuantity(quantity):
    if type(quantity) != int:
        raise ValidationError("Quantity must be an integer.")

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")


def validateStockAvailability(quantity, stock):
    if quantity > stock:
        raise InsufficientStockError("Not enough stock.")


def validateOrderStatus(status):
    statuses = ["Pending", "Confirmed", "Processing",
                "Shipped", "Delivered", "Cancelled"]

    if status not in statuses:
        raise ValidationError("Invalid order status.")


def validateShippingAddress(address):
    validateNotEmpty(address)


def validateId(id):
    validateNotEmpty(id)