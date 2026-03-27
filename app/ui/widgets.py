from PyQt6.QtWidgets import QLineEdit, QPushButton
from PyQt6.QtGui import QIntValidator

class DigitLineEdit(QLineEdit):
    def __init__(self, parent=None, min_value=1, max_value=1000000):
        super().__init__(parent)
        self.setValidator(QIntValidator(min_value, max_value))
        self.setPlaceholderText("Сумма")

class AccentButton(QPushButton):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setStyleSheet("""
            QPushButton {
                background-color: #007acc;
                color: white;
                border-radius: 5px;
                padding: 6px;
            }
            QPushButton:hover {
                background-color: #005f99;
            }
        """)