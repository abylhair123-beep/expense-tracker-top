import sqlite3
from app.data.db import get_connection
from app.core.models import Expense
from typing import List

class ExpenseRepository:
    def __init__(self):
        pass

    def add_expense(self, expense: Expense):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO expenses (amount, category, description, date)
            VALUES (?, ?, ?, ?)
            """,
            (expense.amount, expense.category, expense.description, expense.date)
        )
        conn.commit()
        conn.close()

    def get_all(self) -> List[Expense]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, amount, category, description, date FROM expenses")
        rows = cursor.fetchall()
        conn.close()
        return [Expense(*row[1:], id=row[0]) for row in rows]

    def get_by_category(self, category: str) -> List[Expense]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, amount, category, description, date FROM expenses WHERE category=?",
            (category,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [Expense(*row[1:], id=row[0]) for row in rows]

    def delete(self, expense_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
        conn.commit()
        conn.close()