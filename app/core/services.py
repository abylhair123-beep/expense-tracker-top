from typing import List
from app.core.models import Expense         # <-- исправлено
from app.data.repository import ExpenseRepository
from collections import defaultdict
from datetime import datetime

class ExpenseService:
    def __init__(self, repository: ExpenseRepository):
        self.repo = repository

    def add_expense(self, expense: Expense):
        if expense.amount <= 0:
            raise ValueError("Сумма расхода должна быть больше нуля")
        if not expense.category:
            raise ValueError("Категория не может быть пустой")
        self.repo.add_expense(expense)

    def get_all_expenses(self) -> List[Expense]:
        return self.repo.get_all()

    def delete_expense(self, expense_id: int):
        self.repo.delete(expense_id)

    def get_expenses_by_category(self, category: str) -> List[Expense]:
        return self.repo.get_by_category(category)

    def get_total_by_category(self) -> dict:
        expenses = self.repo.get_all()
        totals = defaultdict(float)
        for exp in expenses:
            totals[exp.category] += exp.amount
        return dict(totals)

    def get_monthly_total(self, month: int, year: int) -> float:
        expenses = self.repo.get_all()
        total = 0.0
        for exp in expenses:
            exp_date = datetime.strptime(exp.date, "%Y-%m-%d")
            if exp_date.year == year and exp_date.month == month:
                total += exp.amount
        return total