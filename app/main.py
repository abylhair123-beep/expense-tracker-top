import sys
import os
import logging

from PyQt6.QtWidgets import QApplication
from core.services import ExpenseService
from data.db import init_db
from data.repository import ExpenseRepository
from viewmodels.expense_vm import ExpenseViewModel
from ui.main_window import MainWindow


def setup_logging():
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.FileHandler("logs/app.log", encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ]
    )


def main():
    setup_logging()
    logger = logging.getLogger(__name__)

    try:
        logger.info("Starting Expense Tracker...")

        init_db()

        repository = ExpenseRepository()
        service = ExpenseService(repository)
        view_model = ExpenseViewModel(service)

        app = QApplication(sys.argv)

        window = MainWindow(view_model)
        window.show()

        logger.info("Application started successfully")

        sys.exit(app.exec())

    except Exception as e:
        logger.exception("Fatal error occurred")
        print(f"Critical error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()