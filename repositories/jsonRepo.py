import json
from exceptions.customExceptions import DatabaseError


class JsonRepository:
    def __init__(self, filePath):
        self.filePath = filePath

    def read(self):
        try:
            with open(self.filePath, "r", encoding="utf-8") as file:
                content = file.read()

                if not content.strip():
                    return []

                return json.loads(content)

        except FileNotFoundError:
            self.write([])
            return []

        except json.JSONDecodeError:
            raise DatabaseError("Invalid JSON format.")

        except PermissionError:
            raise DatabaseError("Cannot access the file.")

    def write(self, data):
        try:
            with open(self.filePath, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

        except PermissionError:
            raise DatabaseError("Cannot write to the file.")

    def getAll(self):
        return self.read()

    def getById(self, id):
        data = self.read()

        for item in data:
            if item["id"] == id:
                return item

        return None

    def add(self, item):
        data = self.read()
        data.append(item)
        self.write(data)

    def update(self, id, item):
        data = self.read()

        for i in range(len(data)):
            if data[i]["id"] == id:
                data[i] = item
                self.write(data)
                return

        raise DatabaseError("ID not found.")

    def delete(self, id):
        data = self.read()

        for item in data:
            if item["id"] == id:
                data.remove(item)
                self.write(data)
                return

        raise DatabaseError("ID not found.")