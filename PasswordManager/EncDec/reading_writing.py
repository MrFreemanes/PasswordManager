from ..EncDec import coding
from ..utils.path import path


# сохранение зашифрованных данных в файл
def save_encrypted_file(password: str,
                        data: dict):
    encrypted = coding.encrypt_data(password, data)
    with open(path(), 'wb') as f:
        f.write(encrypted)


# чтение и расшифровка файла
def load_encrypted_file(password: str) -> dict:
    print(path())
    with open(path(), 'rb') as f:
        content = f.read()
    return coding.decrypt_data(password, content)
