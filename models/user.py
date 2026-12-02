class User:
    def __init__(self, id, name, surname, email, password, role, createdAt):
        self.id = id
        self.name = name
        self.surname = surname
        self.email = email
        self.password = password
        self.role = role
        self.createdAt = createdAt

    def getFullname(self):
        return f"{self.name} {self.surname}".strip()

    def changePassword(self, newPassword):
        if not newPassword or len(newPassword) < 6:
            raise ValueError("Password must be at least 6 characters long.")
        self.password = newPassword

    def getProfile(self):
        return {
            "id": self.id,
            "fullName": self.getFullname(),
            "email": self.email,
            "role": self.role,
            "createdAt": self.createdAt,
        }
