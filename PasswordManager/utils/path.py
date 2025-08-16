import os

def path():
    APP_NAME = "PasswordManager"

    appdata_path = os.path.join(os.getenv("LOCALAPPDATA"), APP_NAME)

    os.makedirs(appdata_path, exist_ok=True)
    return os.path.join(appdata_path, "data.dat")

# C:\Users\..\AppData\Local\PasswordManager\data.dat