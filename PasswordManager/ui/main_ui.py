import sys, os

from PySide6.QtWidgets import (QMainWindow, QHeaderView, QApplication, QLabel,
                               QTableWidget, QTableWidgetItem, QDialog)
from PySide6.QtCore import Qt

from PasswordManager.ui.auth import login_window, register_window
from PasswordManager.ui.entries import details_window, add_window
from PasswordManager.ui.Qt.ui_untitled import Ui_MainWindow
from PasswordManager.EncDec import reading_writing
from PasswordManager.utils import record, path
from PasswordManager.ui.MessageBox import message


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.data = None
        self.password = None
        self.unsaved_changes = False

        self.login_window()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle('PasswordManager')
        self.ui.MainTableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.update_table()

        self.ui.MainTableWidget.cellDoubleClicked.connect(self.show_details_window)

        self.ui.pushButton_save.clicked.connect(self.save_data)
        self.ui.pushButton_add.clicked.connect(self.add_window)

    def update_table(self):
        self.ui.MainTableWidget.setRowCount(len(self.data))

        for row, (record_id, entry) in enumerate(self.data.items()):
            name_item = QTableWidgetItem(entry["name"])
            login_item = QTableWidgetItem(entry["login"])
            pass_item = QTableWidgetItem("••••••")

            name_item.setData(Qt.UserRole, record_id)

            for item in (name_item, login_item, pass_item):
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)

            self.ui.MainTableWidget.setItem(row, 0, name_item)
            self.ui.MainTableWidget.setItem(row, 1, login_item)
            self.ui.MainTableWidget.setItem(row, 2, pass_item)

    def show_details_window(self, row, column):
        item = self.ui.MainTableWidget.item(row, 0)
        record_id = item.data(Qt.UserRole)

        details = details_window.DetailsWindow(self.data, record_id)
        details.show_details()

        if details.exec():
            if not self.data == details.data:
                self.unsaved_changes = True
                self.data = details.data
                self.update_table()

    def login_window(self):
        if not os.path.exists(path.path()):
            register = register_window.RegisterWindow()
            if register.exec() != QDialog.Accepted:
                sys.exit()

        login = login_window.LoginWindow()
        if login.exec() != QDialog.Accepted:
            sys.exit()
        self.password = login.password
        self.data = login.data

    def add_window(self):
        add = add_window.AddWindow(self.data)
        if add.exec():
            if not self.data == add.data:
                self.data = add.data
                self.save_data()
                self.update_table()

    def save_data(self):
        reading_writing.save_encrypted_file(self.password, self.data)
        self.unsaved_changes = False

    def closeEvent(self, event):
        if self.unsaved_changes:
            if message.save_message(self):
                self.save_data()
                event.accept()
        event.accept()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
