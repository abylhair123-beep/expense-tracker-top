from PyQt6.QtWidgets import QMessageBox, QWidget

def show_error(parent: QWidget, message: str):
    msg = QMessageBox(parent)
    msg.setWindowTitle("Ошибка")
    msg.setText(message)
    msg.setIcon(QMessageBox.Icon.Critical)
    msg.exec()

def show_info(parent: QWidget, message: str):
    msg = QMessageBox(parent)
    msg.setWindowTitle("Информация")
    msg.setText(message)
    msg.setIcon(QMessageBox.Icon.Information)
    msg.exec()

def show_confirm(parent: QWidget, message: str) -> bool:
    msg = QMessageBox(parent)
    msg.setWindowTitle("Подтверждение")
    msg.setText(message)
    msg.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
    msg.setIcon(QMessageBox.Icon.Question)
    result = msg.exec()
    return result == QMessageBox.StandardButton.Yes