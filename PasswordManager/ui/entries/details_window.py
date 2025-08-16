import copy

from PySide6.QtWidgets import QDialog, QApplication

from PasswordManager.ui.Qt.ui_details import Ui_DetailsWindow
from PasswordManager.utils.wrappers import data_verification


class DetailsWindow(QDialog):
    """
    Окно детального просмотра записи. Копирование логина/пароля.
    Редактирование записи. Сохранение изменений по кнопке.
    """

    def __init__(self, data: dict, recording_id: str):
        super().__init__()

        self.data = copy.deepcopy(data)
        self.recording_id = recording_id

        self.name = self.data[self.recording_id]['name']
        self.login = self.data[self.recording_id]['login']
        self.password = self.data[self.recording_id]['password']
        self.description = self.data[self.recording_id]['description']
        self.date = self.data[self.recording_id]['date_added']

        self.ui = Ui_DetailsWindow()
        self.ui.setupUi(self)

        self.setWindowTitle('Details')

        self.ui.lineEdit_name.textChanged.connect(self.change_name)
        self.ui.lineEdit_login.textChanged.connect(self.change_login)
        self.ui.lineEdit_password.textChanged.connect(self.change_password)
        self.ui.textEdit.textChanged.connect(self.change_description)
        self.ui.pushButton_copy_login.clicked.connect(self.copy_login)
        self.ui.pushButton_copy_password.clicked.connect(self.copy_password)
        self.ui.pushButton_delete.clicked.connect(self.delete_data)
        self.ui.pushButton_save.clicked.connect(self.save_data)

    def show_details(self):
        self.ui.lineEdit_name.setText(self.name)
        self.ui.lineEdit_login.setText(self.login)
        self.ui.lineEdit_password.setText(self.password)
        self.ui.textEdit.setText(self.description)
        self.ui.label_date.setText(self.date)

    """Фиксирование изменений полей."""

    def change_name(self):
        self.data[self.recording_id]['name'] = self.ui.lineEdit_name.text()

    def change_login(self):
        self.data[self.recording_id]['login'] = self.ui.lineEdit_login.text()

    def change_password(self):
        self.data[self.recording_id]['password'] = self.ui.lineEdit_password.text()

    def change_description(self):
        self.data[self.recording_id]['description'] = self.ui.textEdit.toPlainText()

    """Копирование логина/пароля."""

    def copy_login(self):
        text = self.ui.lineEdit_login.text()
        if text:
            QApplication.clipboard().setText(text)

    def copy_password(self):
        text = self.ui.lineEdit_password.text()
        if text:
            QApplication.clipboard().setText(text)

    """удаление сохранение данных."""

    def delete_data(self):
        del self.data[self.recording_id]
        self.accept()

    @data_verification
    def save_data(self, name, login, password):
        self.accept()

