from decimal import Decimal
from database.db_connection import get_connection
from models.budget import Budget


class BudgetService:
    def create_budget(self, budget):
        if not isinstance(budget, Budget):
            raise TypeError("Expected a Budget object.")
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            sql = (
                "INSERT INTO budgets "
                "(period_name, start_date, end_date, planned_income, spending_limit) "
                "VALUES (%s, %s, %s, %s, %s)"
            )
            values = (
                budget.period_name,
                budget.start_date,
                budget.end_date,
                budget.planned_income,
                budget.spending_limit,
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

    def get_all_budgets(self):
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, period_name, start_date, end_date, planned_income, spending_limit "
                "FROM budgets ORDER BY start_date DESC, id DESC"
            )
            return cursor.fetchall()
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    def get_budget_summary(self, budget_id):
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM budgets WHERE id = %s", (budget_id,))
            budget = cursor.fetchone()
            if not budget:
                return None

            cursor.execute(
                "SELECT "
                "COALESCE(SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE 0 END), 0) AS total_income, "
                "COALESCE(SUM(CASE WHEN transaction_type = 'expense' THEN amount ELSE 0 END), 0) AS total_expenses "
                "FROM transactions "
                "WHERE transaction_date BETWEEN %s AND %s",
                (budget["start_date"], budget["end_date"]),
            )
            totals = cursor.fetchone()
            total_income = Decimal(str(totals["total_income"]))
            total_expenses = Decimal(str(totals["total_expenses"]))
            spending_limit = Decimal(str(budget["spending_limit"]))

            return {
                "budget_id": budget["id"],
                "period_name": budget["period_name"],
                "start_date": budget["start_date"],
                "end_date": budget["end_date"],
                "planned_income": Decimal(str(budget["planned_income"])),
                "spending_limit": spending_limit,
                "total_income": total_income,
                "total_expenses": total_expenses,
                "remaining_cash": total_income - total_expenses,
                "remaining_budget": spending_limit - total_expenses,
            }
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()