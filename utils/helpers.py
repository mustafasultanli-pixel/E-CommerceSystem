import uuid
from datetime import datetime


def generateId():
    return str(uuid.uuid4())


def getDate():
    return datetime.now().strftime("%Y-%m-%d")