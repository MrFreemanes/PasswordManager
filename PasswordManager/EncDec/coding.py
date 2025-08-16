from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

import json
import base64
import os


# генерация ключа
def get_key(password: str, salt: bytes) -> bytes:
    kfd = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100_000
    )

    return base64.urlsafe_b64encode(kfd.derive(password.encode()))


# случайная соль
def generate_salt(length: int = 16) -> bytes:
    return os.urandom(length)


# шифрование
def encrypt_data(password: str, data: dict) -> bytes:
    salt = generate_salt()
    key = get_key(password, salt)
    fernet = Fernet(key)

    json_data = json.dumps(data).encode()
    encrypted = fernet.encrypt(json_data)

    return salt + encrypted


# расшифровка
def decrypt_data(password: str, content: bytes) -> dict:
    salt = content[:16]
    encrypted = content[16:]
    key = get_key(password, salt)
    fernet = Fernet(key)

    decrypted = fernet.decrypt(encrypted)
    return json.loads((decrypted.decode()))
