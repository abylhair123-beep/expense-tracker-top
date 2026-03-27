from dataclasses import dataclass
from typing import Optional

@dataclass
class Expense:
    amount: float
    category: str
    description: Optional[str]
    date: str  # формат YYYY-MM-DD
    id: Optional[int] = None  # ID в базе, заполняется после сохранения