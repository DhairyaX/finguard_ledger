from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Account:
    account_id: str
    owner_name: str
    currency: str
    opening_balance: float
    monthly_budget: float

    def budget_utilization(self, spent: float) -> float:
        if self.monthly_budget <= 0:
            return 0.0
        return (spent / self.monthly_budget) * 100.0

    def can_spend(self, amount: float, current_spent: float) -> bool:
        remaining = self.monthly_budget - current_spent
        return remaining >= amount


def make_demo_account() -> Account:
    return Account(
        account_id="acct-1001",
        owner_name="Avery Quinn",
        currency="USD",
        opening_balance=5000.0,
        monthly_budget=2200.0,
    )
