from utils.helpers import generateId, getDate
from utils.validators import validatePassword
from exceptions.customExceptions import InvalidCredentialsError


class User:
    def __init__(self, id, name, surname, email, password, role, createdAt, isBlocked=False):
        self.id = id or generateId()
        self.name = name
        self.surname = surname
        self.email = email
        self.__password = password
        self.role = role
        self.createdAt = createdAt or getDate()
        self.isBlocked = isBlocked

    def getFullname(self):
        return f"{self.name} {self.surname}".strip()

    def checkPassword(self, password):
        return self.__password == password

    def changePassword(self, oldPassword, newPassword):
        if not self.checkPassword(oldPassword):
            raise InvalidCredentialsError("Incorrect old password.")

        validatePassword(newPassword)
        self.__password = newPassword

    def getProfile(self):
        return {
            "id": self.id,
            "fullName": self.getFullname(),
            "email": self.email,
            "role": self.role,
            "createdAt": self.createdAt
        }

    def getDashboard(self):
        return "User Dashboard"

    def toDict(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "email": self.email,
            "password": self.__password,
            "role": self.role,
            "createdAt": self.createdAt,
            "isBlocked": self.isBlocked
        }

    @classmethod
    def fromDict(cls, data):
        return cls(
            data["id"],
            data["name"],
            data["surname"],
            data["email"],
            data["password"],
            data["role"],
            data["createdAt"],
            data["isBlocked"]
        )