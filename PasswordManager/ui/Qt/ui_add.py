# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'addgvqGUK.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QTextEdit, QVBoxLayout, QWidget)

class Ui_AddWindow(object):
    def setupUi(self, AddWindow):
        if not AddWindow.objectName():
            AddWindow.setObjectName(u"AddWindow")
        AddWindow.resize(370, 252)
        AddWindow.setMinimumSize(QSize(370, 252))
        AddWindow.setMaximumSize(QSize(370, 252))
        AddWindow.setSizeIncrement(QSize(0, 0))
        self.verticalLayout = QVBoxLayout(AddWindow)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.lineEdit_name = QLineEdit(AddWindow)
        self.lineEdit_name.setObjectName(u"lineEdit_name")
        font = QFont()
        font.setFamilies([u"Calibri"])
        font.setPointSize(11)
        self.lineEdit_name.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_name, 0, 2, 1, 1)

        self.pushButton_add = QPushButton(AddWindow)
        self.pushButton_add.setObjectName(u"pushButton_add")

        self.gridLayout.addWidget(self.pushButton_add, 5, 3, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(198, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.pushButton_cancel = QPushButton(AddWindow)
        self.pushButton_cancel.setObjectName(u"pushButton_cancel")
        self.pushButton_cancel.setAutoDefault(False)

        self.horizontalLayout.addWidget(self.pushButton_cancel)


        self.gridLayout.addLayout(self.horizontalLayout, 5, 2, 1, 1)

        self.label_description = QLabel(AddWindow)
        self.label_description.setObjectName(u"label_description")
        self.label_description.setFont(font)
        self.label_description.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_description, 3, 1, 1, 1)

        self.lineEdit_login = QLineEdit(AddWindow)
        self.lineEdit_login.setObjectName(u"lineEdit_login")
        self.lineEdit_login.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_login, 1, 2, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 2, 0, 1, 1)

        self.label_password = QLabel(AddWindow)
        self.label_password.setObjectName(u"label_password")
        self.label_password.setFont(font)
        self.label_password.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_password, 2, 1, 1, 1)

        self.label_login = QLabel(AddWindow)
        self.label_login.setObjectName(u"label_login")
        self.label_login.setFont(font)
        self.label_login.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_login, 1, 1, 1, 1)

        self.lineEdit_password = QLineEdit(AddWindow)
        self.lineEdit_password.setObjectName(u"lineEdit_password")
        self.lineEdit_password.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_password, 2, 2, 1, 1)

        self.textEdit = QTextEdit(AddWindow)
        self.textEdit.setObjectName(u"textEdit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.textEdit.sizePolicy().hasHeightForWidth())
        self.textEdit.setSizePolicy(sizePolicy)
        self.textEdit.setMaximumSize(QSize(16777215, 100))
        self.textEdit.setFont(font)

        self.gridLayout.addWidget(self.textEdit, 3, 2, 1, 1)

        self.label_name = QLabel(AddWindow)
        self.label_name.setObjectName(u"label_name")
        self.label_name.setFont(font)
        self.label_name.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_name, 0, 1, 1, 1)

        self.pushButton_generate = QPushButton(AddWindow)
        self.pushButton_generate.setObjectName(u"pushButton_generate")
        self.pushButton_generate.setAutoDefault(False)

        self.gridLayout.addWidget(self.pushButton_generate, 2, 3, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer, 4, 2, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout)


        self.retranslateUi(AddWindow)

        QMetaObject.connectSlotsByName(AddWindow)
    # setupUi

    def retranslateUi(self, AddWindow):
        AddWindow.setWindowTitle(QCoreApplication.translate("AddWindow", u"Dialog", None))
        self.pushButton_add.setText(QCoreApplication.translate("AddWindow", u"Add", None))
        self.pushButton_cancel.setText(QCoreApplication.translate("AddWindow", u"Cancel", None))
        self.label_description.setText(QCoreApplication.translate("AddWindow", u"Description:", None))
        self.label_password.setText(QCoreApplication.translate("AddWindow", u"Password:", None))
        self.label_login.setText(QCoreApplication.translate("AddWindow", u"Login:", None))
        self.label_name.setText(QCoreApplication.translate("AddWindow", u"Name:", None))
        self.pushButton_generate.setText(QCoreApplication.translate("AddWindow", u"Gererate", None))
    # retranslateUi

