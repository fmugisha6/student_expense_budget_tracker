import io
import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from unittest.mock import Mock, patch

from models.budget_history import BudgetHistory
from interface.menu import Menu
from main import main


class TestMenu(unittest.TestCase):
    def setUp(self):
        self.menu = Menu()
        self.budgets = [
            {
                "id": 1,
                "period_name": "November",
                "start_date": "2026-11-01",
                "end_date": "2026-11-30",
            }
        ]

    def test_saves_selected_budget_summary_to_history(self):
        summary = {
            "total_income": Decimal("1000"),
            "total_expenses": Decimal("250"),
            "remaining_cash": Decimal("750"),
            "remaining_budget": Decimal("500"),
        }
        self.menu.budget_service.get_all_budgets = lambda: self.budgets
        self.menu.budget_service.get_budget_summary = lambda budget_id: summary
        save_history = Mock(return_value=9)
        self.menu.report_service.save_budget_history = save_history

        output = io.StringIO()
        with patch("builtins.input", return_value="1"), redirect_stdout(output):
            self.menu._save_budget_history()

        self.assertIn("saved to history. ID: 9", output.getvalue())
        save_history.assert_called_once_with(
            BudgetHistory(
                budget_id=1,
                total_income=Decimal("1000"),
                total_expenses=Decimal("250"),
                remaining_cash=Decimal("750"),
                remaining_budget=Decimal("500"),
            )
        )

    def test_displays_saved_budget_history(self):
        history = [
            {
                "id": 9,
                "saved_at": "2026-11-22 12:00:00",
                "total_income": Decimal("1000"),
                "total_expenses": Decimal("250"),
                "remaining_cash": Decimal("750"),
                "remaining_budget": Decimal("500"),
            }
        ]
        self.menu.budget_service.get_all_budgets = lambda: self.budgets
        self.menu.report_service.get_budget_history = lambda budget_id: history

        output = io.StringIO()
        with patch("builtins.input", return_value="1"), redirect_stdout(output):
            self.menu._view_budget_history()

        self.assertIn("History ID: 9", output.getvalue())
        self.assertIn("Total expenses: 250", output.getvalue())

    def test_delete_reports_when_transaction_does_not_exist(self):
        self.menu.transaction_service.delete_transaction = lambda transaction_id: False

        output = io.StringIO()
        with patch("builtins.input", return_value="99"), redirect_stdout(output):
            self.menu._delete_transaction()

        self.assertIn("Transaction not found.", output.getvalue())

    def test_invalid_menu_choice_is_reported_and_exit_works(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["invalid", "0"]):
            with redirect_stdout(output):
                self.menu.run()

        self.assertIn("Invalid choice!", output.getvalue())
        self.assertIn("Thank you for using", output.getvalue())

    def test_ctrl_c_during_menu_shows_friendly_message(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            with redirect_stdout(output):
                self.menu.run()

        self.assertIn("Application has been force quit.", output.getvalue())

    def test_ctrl_c_during_startup_shows_friendly_message(self):
        output = io.StringIO()
        with patch("main.get_connection", side_effect=KeyboardInterrupt):
            with redirect_stdout(output):
                main()

        self.assertIn("Application has been force quit.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
