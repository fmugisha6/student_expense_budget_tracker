from datetime import datetime
from decimal import Decimal, InvalidOperation

def validate_amount(value):
    try:
        amount = Decimal(value)
        if not amount.is_finite():
            raise ValueError("Amount must be a valid number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        return amount
    except (InvalidOperation, TypeError):
        raise ValueError("Please enter a valid amount.")

def validate_text(value, field_name):
    value = value.strip()
    if not value:
        raise ValueError(f"{field_name} cannot be empty.")
    return value

def validate_transaction_type(value):
    value = value.strip().lower()
    if value not in ("income", "expense"):
        raise ValueError("Transaction type must be income or expense.")
    return value

def validate_date(value):
    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except (ValueError, AttributeError):
        raise ValueError("Date must be in YYYY-MM-DD format.")

def validate_positive_integer(value):
    try:
        number = int(value)
    except (ValueError, TypeError):
        raise ValueError("Please enter a valid whole number.")
    if number <= 0:
        raise ValueError("Number must be greater than zero.")
    return number