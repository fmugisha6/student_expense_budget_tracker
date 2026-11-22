import unittest
from decimal import Decimal
from datetime import date
from utils.validators import (
    validate_amount,
    validate_text,
    validate_transaction_type,
    validate_date,
    validate_positive_integer
)

class TestValidators(unittest.TestCase):
    def test_valid_amount(self):
        result = validate_amount("3500")
        self.assertEqual(result, Decimal("3500"))

    def test_zero_amount_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_amount("0")

    def test_negative_amount_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_amount("-100")

    def test_invalid_amount_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_amount("hello")

    def test_valid_text(self):
        result = validate_text("Food", "Category")
        self.assertEqual(result, "Food")
