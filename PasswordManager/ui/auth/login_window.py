from PySide6.QtWidgets import QDialog

from PasswordManager.ui.Qt.ui_login import Ui_LoginWindow
from PasswordManager.EncDec import reading_writing


class LoginWindow(QDialog):
    """
    Окно входа. Проверка через попытку расшифровать файл.
    """
    def __init__(self):
        super().__init__()

        self.data = None
        self.password = None

        self.ui = Ui_LoginWindow()
        self.ui.setupUi(self)

        self.setWindowTitle('Login')

        self.ui.LoginPushButton.clicked.connect(self.check_password)

    def check_password(self):
        """
        Проверка пароля.
        """
        self.password = self.ui.lineEdit.text()

        try:
            self.data = reading_writing.load_encrypted_file(self.password)
            self.accept()
        except Exception as err:
            self.ui.lineEdit.setText('')
            if err:
                self.ui.label.setText('Неверный пароль')
            else:
                self.ui.label.setText(f'ERROR: {err}')
