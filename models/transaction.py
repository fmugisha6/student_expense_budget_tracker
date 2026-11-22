from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Transaction:
    transaction_type: str
    amount: Decimal
    category: str
    description: str
    transaction_date: date
    id: int = None

    def __post_init__(self):
        if self.transaction_type not in ("income", "expense"):
            raise ValueError("Transaction type must be income or expense.")
        self.amount = Decimal(str(self.amount))
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero.")