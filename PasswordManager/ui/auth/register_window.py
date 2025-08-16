from PySide6.QtWidgets import QDialog

from PasswordManager.ui.Qt.ui_register import Ui_RegisterWindow
from PasswordManager.EncDec import reading_writing


class RegisterWindow(QDialog):
    """
    Окно регистрации. Всплывает если нет файла по указанному пути.
    """
    def __init__(self):
        super().__init__()

        self.ui = Ui_RegisterWindow()
        self.ui.setupUi(self)

        self.setWindowTitle('Register')

        self.ui.RegisterPushButton.clicked.connect(self.register)

    def register(self):
        """
        Сравнение 2-х паролей и их длинны.
        """
        password_1 = self.ui.lineEdit_password_1.text()
        password_2 = self.ui.lineEdit_password_2.text()

        if len(password_1) >= 8:
            if password_1 == password_2:
                reading_writing.save_encrypted_file(password_1, {})
                self.accept()
            else:
                self.ui.label.setText('The passwords do not match')
        else:
            self.ui.label.setText('Password must be more than 8 characters')