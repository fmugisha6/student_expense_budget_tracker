from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Budget:
    period_name: str
    start_date: date
    end_date: date
    planned_income: Decimal
    spending_limit: Decimal
    id: int = None

    def __post_init__(self):
        self.planned_income = Decimal(str(self.planned_income))
        self.spending_limit = Decimal(str(self.spending_limit))
        if not self.period_name.strip():
            raise ValueError("Period name cannot be empty.")
        if self.end_date < self.start_date:
            raise ValueError("End date cannot be before start date.")
        if self.planned_income < 0 or self.spending_limit < 0:
            raise ValueError("Budget values cannot be negative.")