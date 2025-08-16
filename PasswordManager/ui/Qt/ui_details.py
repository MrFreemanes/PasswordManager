# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'detailsZvXEbP.ui'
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

class Ui_DetailsWindow(object):
    def setupUi(self, DetailsWindow):
        if not DetailsWindow.objectName():
            DetailsWindow.setObjectName(u"DetailsWindow")
        DetailsWindow.resize(320, 289)
        DetailsWindow.setMinimumSize(QSize(320, 289))
        DetailsWindow.setMaximumSize(QSize(320, 289))
        self.verticalLayout = QVBoxLayout(DetailsWindow)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_password = QLabel(DetailsWindow)
        self.label_password.setObjectName(u"label_password")
        self.label_password.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_password, 2, 0, 1, 1)

        self.label_login = QLabel(DetailsWindow)
        self.label_login.setObjectName(u"label_login")
        font = QFont()
        font.setFamilies([u"Calibri"])
        font.setPointSize(11)
        self.label_login.setFont(font)
        self.label_login.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_login, 1, 0, 1, 1)

        self.textEdit = QTextEdit(DetailsWindow)
        self.textEdit.setObjectName(u"textEdit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.textEdit.sizePolicy().hasHeightForWidth())
        self.textEdit.setSizePolicy(sizePolicy)
        self.textEdit.setMinimumSize(QSize(0, 150))
        self.textEdit.setMaximumSize(QSize(16777215, 150))
        font1 = QFont()
        font1.setFamilies([u"Calibri"])
        font1.setPointSize(10)
        self.textEdit.setFont(font1)

        self.gridLayout.addWidget(self.textEdit, 5, 0, 1, 3)

        self.lineEdit_name = QLineEdit(DetailsWindow)
        self.lineEdit_name.setObjectName(u"lineEdit_name")
        self.lineEdit_name.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_name, 0, 1, 1, 1)

        self.pushButton_copy_login = QPushButton(DetailsWindow)
        self.pushButton_copy_login.setObjectName(u"pushButton_copy_login")
        self.pushButton_copy_login.setAutoDefault(False)

        self.gridLayout.addWidget(self.pushButton_copy_login, 1, 2, 1, 1)

        self.label_name = QLabel(DetailsWindow)
        self.label_name.setObjectName(u"label_name")
        self.label_name.setFont(font)
        self.label_name.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_name, 0, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_4 = QLabel(DetailsWindow)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font)

        self.horizontalLayout.addWidget(self.label_4)

        self.label_date = QLabel(DetailsWindow)
        self.label_date.setObjectName(u"label_date")
        self.label_date.setFont(font)

        self.horizontalLayout.addWidget(self.label_date)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.pushButton_delete = QPushButton(DetailsWindow)
        self.pushButton_delete.setObjectName(u"pushButton_delete")
        self.pushButton_delete.setAutoDefault(False)

        self.horizontalLayout.addWidget(self.pushButton_delete)

        self.pushButton_save = QPushButton(DetailsWindow)
        self.pushButton_save.setObjectName(u"pushButton_save")
        self.pushButton_save.setAutoDefault(False)

        self.horizontalLayout.addWidget(self.pushButton_save)


        self.gridLayout.addLayout(self.horizontalLayout, 6, 0, 1, 3)

        self.lineEdit_password = QLineEdit(DetailsWindow)
        self.lineEdit_password.setObjectName(u"lineEdit_password")
        self.lineEdit_password.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_password, 2, 1, 1, 1)

        self.lineEdit_login = QLineEdit(DetailsWindow)
        self.lineEdit_login.setObjectName(u"lineEdit_login")
        self.lineEdit_login.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_login, 1, 1, 1, 1)

        self.pushButton_copy_password = QPushButton(DetailsWindow)
        self.pushButton_copy_password.setObjectName(u"pushButton_copy_password")
        self.pushButton_copy_password.setAutoDefault(False)

        self.gridLayout.addWidget(self.pushButton_copy_password, 2, 2, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout)


        self.retranslateUi(DetailsWindow)

        QMetaObject.connectSlotsByName(DetailsWindow)
    # setupUi

    def retranslateUi(self, DetailsWindow):
        DetailsWindow.setWindowTitle(QCoreApplication.translate("DetailsWindow", u"Dialog", None))
        self.label_password.setText(QCoreApplication.translate("DetailsWindow", u"Password:", None))
        self.label_login.setText(QCoreApplication.translate("DetailsWindow", u"Login:", None))
        self.pushButton_copy_login.setText(QCoreApplication.translate("DetailsWindow", u"Copy", None))
        self.label_name.setText(QCoreApplication.translate("DetailsWindow", u"Name:", None))
        self.label_4.setText(QCoreApplication.translate("DetailsWindow", u"Date:", None))
        self.label_date.setText(QCoreApplication.translate("DetailsWindow", u"TextLabel", None))
        self.pushButton_delete.setText(QCoreApplication.translate("DetailsWindow", u"Delete", None))
        self.pushButton_save.setText(QCoreApplication.translate("DetailsWindow", u"Save", None))
        self.pushButton_copy_password.setText(QCoreApplication.translate("DetailsWindow", u"Copy", None))
    # retranslateUi

