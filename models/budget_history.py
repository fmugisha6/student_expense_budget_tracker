from dataclasses import dataclass
from decimal import Decimal


@dataclass
class BudgetHistory:
    budget_id: int
    total_income: Decimal
    total_expenses: Decimal
    remaining_cash: Decimal
    remaining_budget: Decimal
    id: int = None