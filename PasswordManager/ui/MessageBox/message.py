from PySide6.QtWidgets import QMessageBox

def save_message(parent = None) -> bool:
    msg = QMessageBox(parent)
    msg.setIcon(QMessageBox.Warning)
    msg.setText('Data not saved. Save and exit?')
    msg.setStandardButtons(QMessageBox.No | QMessageBox.Yes)
    msg.setDefaultButton(QMessageBox.Yes)

    result = msg.exec()
    return result == QMessageBox.Yes
