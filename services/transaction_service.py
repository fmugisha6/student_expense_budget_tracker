from database.db_connection import get_connection
from models.transaction import Transaction


class TransactionService:
    def add_transaction(self, transaction):
        if not isinstance(transaction, Transaction):
            raise TypeError("Expected a Transaction object.")
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            sql = (
                "INSERT INTO transactions "
                "(transaction_type, amount, category, description, transaction_date) "
                "VALUES (%s, %s, %s, %s, %s)"
            )
            values = (
                transaction.transaction_type,
                transaction.amount,
                transaction.category,
                transaction.description,
                transaction.transaction_date,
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

    def get_all_transactions(self):
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, transaction_type, amount, category, description, "
                "transaction_date "
                "FROM transactions ORDER BY transaction_date DESC, id DESC"
            )
            return cursor.fetchall()
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    def update_transaction(self, transaction):
        if not isinstance(transaction, Transaction) or transaction.id is None:
            raise ValueError("A Transaction with a valid ID is required.")
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            sql = (
                "UPDATE transactions "
                "SET transaction_type = %s, amount = %s, category = %s, "
                "description = %s, transaction_date = %s "
                "WHERE id = %s"
            )
            values = (
                transaction.transaction_type,
                transaction.amount,
                transaction.category,
                transaction.description,
                transaction.transaction_date,
                transaction.id,
            )
            cursor.execute(sql, values)
            connection.commit()
            return cursor.rowcount > 0
        except Exception:
            if connection:
                connection.rollback()
            raise
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    def delete_transaction(self, transaction_id):
        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM transactions WHERE id = %s", (transaction_id,)
            )
            connection.commit()
            return cursor.rowcount > 0
        except Exception:
            if connection:
                connection.rollback()
            raise
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()