import sys
import types
import unittest
from datetime import date
from unittest.mock import MagicMock, patch

# Until Frank's real db_connection.py is merged, provide a fake one.
try:
    from database.db_connection import get_connection  # noqa: F401
except ImportError:
    fake_module = types.ModuleType("database.db_connection")
    fake_module.get_connection = MagicMock()
    sys.modules["database.db_connection"] = fake_module

from models.transaction import Transaction
from services.transaction_service import TransactionService


def make_fake_connection(lastrowid=None, rowcount=0, rows=None):
    cursor = MagicMock()
    cursor.lastrowid = lastrowid
    cursor.rowcount = rowcount
    cursor.fetchall.return_value = rows or []
    connection = MagicMock()
    connection.cursor.return_value = cursor
    return connection, cursor


def sample_transaction(tx_id=None):
    return Transaction(
        "income", 100000, "Scholarship", "Test", date(2026, 11, 1), id=tx_id
    )


class TestTransactionService(unittest.TestCase):
    @patch("services.transaction_service.get_connection")
    def test_add_returns_new_id_and_commits(self, mock_get):
        connection, cursor = make_fake_connection(lastrowid=7)
        mock_get.return_value = connection

        new_id = TransactionService().add_transaction(sample_transaction())

        self.assertEqual(new_id, 7)
        connection.commit.assert_called_once()

    @patch("services.transaction_service.get_connection")
    def test_add_rolls_back_on_error(self, mock_get):
        connection, cursor = make_fake_connection()
        cursor.execute.side_effect = RuntimeError("database error")
        mock_get.return_value = connection

        with self.assertRaises(RuntimeError):
            TransactionService().add_transaction(sample_transaction())
        connection.rollback.assert_called_once()

    def test_add_rejects_non_transaction(self):
        with self.assertRaises(TypeError):
            TransactionService().add_transaction("not a transaction")

    @patch("services.transaction_service.get_connection")
    def test_get_all_returns_rows(self, mock_get):
        rows = [{"id": 1, "transaction_type": "income"}]
        connection, cursor = make_fake_connection(rows=rows)
        mock_get.return_value = connection

        self.assertEqual(TransactionService().get_all_transactions(), rows)

    @patch("services.transaction_service.get_connection")
    def test_update_true_when_row_changed(self, mock_get):
        connection, cursor = make_fake_connection(rowcount=1)
        mock_get.return_value = connection

        self.assertTrue(TransactionService().update_transaction(sample_transaction(3)))

    def test_update_requires_id(self):
        with self.assertRaises(ValueError):
            TransactionService().update_transaction(sample_transaction())

    @patch("services.transaction_service.get_connection")
    def test_delete_true_when_row_deleted(self, mock_get):
        connection, cursor = make_fake_connection(rowcount=1)
        mock_get.return_value = connection

        self.assertTrue(TransactionService().delete_transaction(1))

    @patch("services.transaction_service.get_connection")
    def test_delete_false_when_id_missing(self, mock_get):
        connection, cursor = make_fake_connection(rowcount=0)
        mock_get.return_value = connection

        self.assertFalse(TransactionService().delete_transaction(999))


if __name__ == "__main__":
    unittest.main()