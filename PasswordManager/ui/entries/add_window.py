import secrets
import string
import copy

from PySide6.QtWidgets import QDialog

from PasswordManager.ui.Qt.ui_add import Ui_AddWindow
from PasswordManager.utils import record
from PasswordManager.EncDec import reading_writing
from PasswordManager.utils.wrappers import data_verification


class AddWindow(QDialog):
    """
    Окно добавления записи. Открывается при нажатии "Add" в главном окне.
    """

    def __init__(self, data):
        super().__init__()

        self.data = copy.deepcopy(data)

        self.ui = Ui_AddWindow()
        self.ui.setupUi(self)

        self.setWindowTitle('Add')

        self.ui.pushButton_add.clicked.connect(self.add_post)
        self.ui.pushButton_generate.clicked.connect(self.generate_password)
        self.ui.pushButton_cancel.clicked.connect(self.accept)

    @data_verification
    def add_post(self, name, login, password):
        """
        Добавление записи. Проверка введенных данных. Вывод ошибок.
        """
        self.data = record.add_record(self.data, name, login, password, self.ui.textEdit.toPlainText())
        self.accept()

    def generate_password(self):
        """
        Генерация пароля из цифр, символов, букв длинной 10.
        """
        length = 10

        chars = ''
        chars += string.ascii_letters
        chars += string.digits
        chars += string.punctuation

        password = ''.join(secrets.choice(chars) for _ in range(length))
        self.ui.lineEdit_password.setText(password)
