from PyQt6.QtCore import QObject, pyqtSignal
from app.core.services import ExpenseService
from app.core.models import Expense
from typing import List

class ExpenseViewModel(QObject):
    expenses_updated = pyqtSignal(list)
    error_occurred = pyqtSignal(str)

    def __init__(self, service: ExpenseService):
        super().__init__()
        self.service = service
        self.expenses: List[Expense] = []

    def load_expenses(self):
        try:
            self.expenses = self.service.get_all_expenses()
            self.expenses_updated.emit(self.expenses)
        except Exception as e:
            self.error_occurred.emit(str(e))

    def add_expense(self, amount: float, category: str, description: str, date: str):
        try:
            expense = Expense(amount=amount, category=category, description=description, date=date)
            self.service.add_expense(expense)
            self.load_expenses()
        except Exception as e:
            self.error_occurred.emit(str(e))

    def delete_expense(self, expense_id: int):
        try:
            self.service.delete_expense(expense_id)
            self.load_expenses()
        except Exception as e:
            self.error_occurred.emit(str(e))

    def get_total_by_category(self) -> dict:
        try:
            return self.service.get_total_by_category()
        except Exception as e:
            self.error_occurred.emit(str(e))
            return {}

    def get_monthly_total(self, month: int, year: int) -> float:
        try:
            return self.service.get_monthly_total(month, year)
        except Exception as e:
            self.error_occurred.emit(str(e))
            return 0.0