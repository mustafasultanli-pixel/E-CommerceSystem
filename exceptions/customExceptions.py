class EcommerceError(Exception):
    pass


class ValidationError(EcommerceError):
    pass


class UserNotFoundError(EcommerceError):
    pass


class ProductNotFoundError(EcommerceError):
    pass


class CategoryNotFoundError(EcommerceError):
    pass


class InsufficientStockError(EcommerceError):
    pass


class InvalidCredentialsError(EcommerceError):
    pass


class DuplicateEmailError(EcommerceError):
    pass


class EmptyCartError(EcommerceError):
    pass


class OrderNotFoundError(EcommerceError):
    pass


class DatabaseError(EcommerceError):
    pass


class PermissionDeniedError(EcommerceError):
    pass