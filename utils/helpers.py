import uuid
from datetime import datetime


def generateId():
    return uuid.uuid4().hex[:8]


def getDate():
    return datetime.now().isoformat()