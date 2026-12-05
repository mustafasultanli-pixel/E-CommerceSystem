# class User:
#     def __init__(self, id, name, surname, email, password, role, createdAt):
#         self.id = id
#         self.name = name
#         self.surname = surname
#         self.email = email
#         self.password = password
#         self.role = role
#         self.createdAt = createdAt

#     def getFullname(self):
#         return f"{self.name} {self.surname}".strip()

#     def changePassword(self, newPassword):
#         if not newPassword or len(newPassword) < 6:
#             raise ValueError("Password must be at least 6 characters long.")
#         self.password = newPassword

#     def getProfile(self):
#         return {
#             "id": self.id,
#             "fullName": self.getFullname(),
#             "email": self.email,
#             "role": self.role,
#             "createdAt": self.createdAt,
#         }
from utils.helpers import generateSalt, hashPassword
from utils.validators import validatePassword


class User:
    def __init__(self, id, name, surname, email, password, role, createdAt):
        self.id = id
        self.name = name
        self.surname = surname
        self.email = email
        self.role = role
        self.createdAt = createdAt
        self.isBlocked = False

        self.__salt = generateSalt()
        self.__password = hashPassword(password, self.__salt)

    def getFullname(self):
        return f"{self.name} {self.surname}".strip()

    def changePassword(self, newPassword):
        validatePassword(newPassword)
        self.__salt = generateSalt()
        self.__password = hashPassword(newPassword, self.__salt)

    def checkPassword(self, password):
        return self.__password == hashPassword(password, self.__salt)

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
            "salt": self.__salt,
            "role": self.role,
            "createdAt": self.createdAt,
            "isBlocked": self.isBlocked
        }