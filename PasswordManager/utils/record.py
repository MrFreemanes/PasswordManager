import uuid
from datetime import datetime


def add_record(data: dict, name: str, login: str, password: str, description: str = '---') -> dict:
    new_id = uuid.uuid4().hex[:8]
    while new_id in data:
        new_id = uuid.uuid4().hex[:8]

    data[new_id] = {
        "name": name,
        "login": login,
        "password": password,
        "description": description,
        "date_added": datetime.now().strftime('%Y-%m-%d')
    }
    return data

