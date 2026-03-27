from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTableWidget, QTableWidgetItem, QComboBox, QLineEdit
)
from PyQt6.QtCore import Qt
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib import animation
import pdfkit
import os

from app.ui.widgets import DigitLineEdit, AccentButton
from app.ui.dialogs import show_error, show_info, show_confirm

WKHTMLTOPDF_PATH = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
if not os.path.exists(WKHTMLTOPDF_PATH):
    print("Внимание: wkhtmltopdf не найден. PDF экспорт не будет работать.")
config = pdfkit.configuration(wkhtmltopdf=WKHTMLTOPDF_PATH)


class MainWindow(QMainWindow):
    def __init__(self, view_model):
        super().__init__()
        self.view_model = view_model
        self.setWindowTitle("Expense Tracker - Топ версия")
        self.setMinimumSize(1000, 700)
        self.setStyleSheet("""
            QWidget { background-color: #1e1e1e; color: #e0e0e0; font-size: 14px; }
            QTableWidget { background-color: #2e2e2e; gridline-color: #444; color: #e0e0e0; alternate-background-color: #252525; }
            QHeaderView::section { background-color: #3c3c3c; color: #ffffff; padding: 4px; border: 1px solid #555; }
        """)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        self.stats_panel = QHBoxLayout()
        self.total_label = QLabel("Всего: 0")
        self.max_label = QLabel("Макс категория: -")
        self.avg_label = QLabel("Средний: 0")
        self.stats_panel.addWidget(self.total_label)
        self.stats_panel.addWidget(self.max_label)
        self.stats_panel.addWidget(self.avg_label)
        main_layout.addLayout(self.stats_panel)

        form_layout = QHBoxLayout()
        self.amount_input = DigitLineEdit()
        form_layout.addWidget(self.amount_input)

        self.category_input = QComboBox()
        self.category_input.addItems(["Еда", "Транспорт", "Подписки", "Другое"])
        form_layout.addWidget(self.category_input)

        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("Описание")
        form_layout.addWidget(self.description_input)

        self.add_button = AccentButton("Добавить")
        self.add_button.clicked.connect(self.add_expense)
        form_layout.addWidget(self.add_button)

        main_layout.addLayout(form_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Сумма", "Категория", "Описание", "Дата", "Удалить"])
        self.table.setAlternatingRowColors(True)
        from PyQt6.QtWidgets import QHeaderView
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        main_layout.addWidget(self.table)

        self.figure = plt.Figure(figsize=(6, 3), facecolor="#1e1e1e")
        self.canvas = FigureCanvas(self.figure)
        main_layout.addWidget(self.canvas)

        self.pdf_button = AccentButton("Экспорт PDF")
        self.pdf_button.clicked.connect(self.export_pdf)
        main_layout.addWidget(self.pdf_button)

        self.view_model.expenses_updated.connect(self.update_table)
        self.view_model.error_occurred.connect(lambda msg: show_error(self, msg))
        self.view_model.load_expenses()

    def add_expense(self):
        amount_text = self.amount_input.text()
        if not amount_text:
            show_error(self, "Введите сумму")
            return
        amount = float(amount_text)
        category = self.category_input.currentText()
        description = self.description_input.text()
        date = datetime.now().strftime("%Y-%m-%d")
        self.view_model.add_expense(amount, category, description, date)
        self.amount_input.clear()
        self.description_input.clear()

    def update_table(self, expenses):
        self.table.setRowCount(len(expenses))
        self.figure.clear()
        totals = {}

        for row, exp in enumerate(expenses):
            for col, value in enumerate([exp.id, exp.amount, exp.category, exp.description or "", exp.date]):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, col, item)

            from functools import partial
            btn = AccentButton("Удалить")
            btn.setStyleSheet("background-color: #cc0000; color:white; border-radius:5px;")
            btn.clicked.connect(partial(self.view_model.delete_expense, exp.id))
            self.table.setCellWidget(row, 5, btn)

            totals[exp.category] = totals.get(exp.category, 0) + exp.amount

        total_sum = sum(exp.amount for exp in expenses)
        self.total_label.setText(f"Всего: {total_sum}")
        if totals:
            max_cat = max(totals, key=totals.get)
            self.max_label.setText(f"Макс категория: {max_cat}")
            avg = total_sum / len(expenses)
            self.avg_label.setText(f"Средний: {avg:.2f}")

        ax = self.figure.add_subplot(111)
        ax.clear()
        categories = list(totals.keys())
        values = list(totals.values())
        bars = ax.bar(categories, [0]*len(values), color="#007acc")
        ax.set_facecolor("#1e1e1e")
        ax.tick_params(colors="white")
        ax.spines['bottom'].set_color('white')
        ax.spines['left'].set_color('white')
        ax.set_title("Расходы по категориям", color="white")

        def animate(i):
            for bar, value in zip(bars, values):
                bar.set_height(value * i / 100)
        ani = animation.FuncAnimation(self.figure, animate, frames=100, interval=5)
        self.canvas.draw()

    def export_pdf(self):
        expenses = self.view_model.get_total_by_category()
        if not expenses:
            show_error(self, "Нет расходов для экспорта")
            return

        total_sum = sum(expenses.values())  # общая сумма

        html = f"""
        <html>
        <head>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 16px; }}
            h1 {{ color: #007acc; }}
            h2 {{ color: #cc0000; }}
        </style>
        </head>
        <body>
        <h1>Отчёт по расходам</h1>
        <h2>Общая сумма: {total_sum}</h2>
        <ul>
        """
        for k, v in expenses.items():
            html += f"<li>{k}: {v}</li>"
        html += "</ul></body></html>"

        pdf_path = "expenses_report.pdf"
        try:
            pdfkit.from_string(html, pdf_path, configuration=config)
            show_info(self, f"PDF экспортирован: {pdf_path}")
        except Exception as e:
            show_error(self, f"Ошибка при экспорте PDF: {e}")