from database.db_connection import get_connection
from models.budget_history import BudgetHistory


class ReportService:
    def get_spending_by_category(self, budget_id):
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT start_date, end_date FROM budgets WHERE id = %s",
                (budget_id,),
            )
            budget = cursor.fetchone()
            if not budget:
                return None

            cursor.execute(
                "SELECT category, SUM(amount) AS total_spent "
                "FROM transactions "
                "WHERE transaction_type = 'expense' "
                "AND transaction_date BETWEEN %s AND %s "
                "GROUP BY category "
                "ORDER BY total_spent DESC",
                (budget["start_date"], budget["end_date"]),
            )
            return cursor.fetchall()
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    def save_budget_history(self, history):
        if not isinstance(history, BudgetHistory):
            raise TypeError("Expected a BudgetHistory object.")
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            sql = (
                "INSERT INTO budget_history "
                "(budget_id, total_income, total_expenses, remaining_cash, remaining_budget) "
                "VALUES (%s, %s, %s, %s, %s)"
            )
            values = (
                history.budget_id,
                history.total_income,
                history.total_expenses,
                history.remaining_cash,
                history.remaining_budget,
            )
            cursor.execute(sql, values)
            connection.commit()
            return cursor.lastrowid
        except Exception:
            if connection:
                connection.rollback()
            raise
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    def get_budget_history(self, budget_id):
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, budget_id, total_income, total_expenses, "
                "remaining_cash, remaining_budget, saved_at "
                "FROM budget_history "
                "WHERE budget_id = %s "
                "ORDER BY saved_at DESC, id DESC",
                (budget_id,),
            )
            return cursor.fetchall()
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()