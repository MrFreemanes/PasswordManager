def data_verification(func):
    def wrapper(self):
        name = self.ui.lineEdit_name.text()
        login = self.ui.lineEdit_login.text()
        password = self.ui.lineEdit_password.text()

        if len(password) >= 4:
            if (name and login) != '':
                func(self, name=name, login=login, password=password)
            else:
                self.ui.label_name.setText('Incorrect filling')
        else:
            self.ui.label_name.setText('password less than 4')

    return wrapper
