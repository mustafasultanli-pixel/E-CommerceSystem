class User:
    def __init__(self, id, name, surname, email, password, role, createdAt):
        self.id = id
        self.name = name
        self.surname = surname
        self.email = email
        self.__password = password
        self.role = role
        self.createdAt = createdAt
        self.isBlocked = False

    def getFullname(self):
        return f"{self.name} {self.surname}".strip()

    def checkPassword(self, password):
        return self.__password == password

    def changePassword(self, newPassword):
        if not newPassword or len(newPassword) < 8:
            raise ValueError("Password must be at least 8 characters long.")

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