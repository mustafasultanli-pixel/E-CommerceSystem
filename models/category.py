class Category:
    def __init__(self, id, name, description, isActive=True):
        self.id = id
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