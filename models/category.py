from utils.helpers import generateId
from utils.validators import validateName, validateDescription


class Category:
    def __init__(self, id, name, description, isActive=True):
        validateName(name)
        validateDescription(description)

        self.id = id or generateId()
        self.name = name
        self.description = description
        self.isActive = isActive

    def toDict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "isActive": self.isActive
        }

    @classmethod
    def fromDict(cls, data):
        return cls(
            data["id"],
            data["name"],
            data["description"],
            data["isActive"]
        )