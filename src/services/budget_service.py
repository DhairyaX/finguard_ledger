from __future__ import annotations

from src.models.account import Account
from src.models.transaction import Transaction


def group_spend_by_category(transactions: list[Transaction]) -> dict[str, float]:
    spend: dict[str, float] = {}
    for tx in transactions:
        if tx.amount < 0:
            spend[tx.category] = spend.get(tx.category, 0.0) + abs(tx.amount)
    return spend


def project_end_of_month_spend(spent_so_far: float, day_of_month: int, days_in_month: int) -> float:
    if day_of_month <= 0 or days_in_month <= 0:
        return spent_so_far
    burn_rate = spent_so_far / day_of_month
    return burn_rate * days_in_month


class BudgetService:
    def build_budget_status(
        self,
        account: Account,
        transactions: list[Transaction],
        day_of_month: int,
        days_in_month: int,
    ) -> dict[str, float]:
        spent = sum(abs(tx.amount) for tx in transactions if tx.amount < 0)
        incoming = sum(tx.amount for tx in transactions if tx.amount > 0)
        projected = project_end_of_month_spend(spent, day_of_month, days_in_month)
        remaining = account.monthly_budget - spent
        utilization = account.budget_utilization(spent)
        return {
            "spent": spent,
            "incoming": incoming,
            "remaining": remaining,
            "utilization": utilization,
            "projected_spend": projected,
        }

    def budget_alerts(self, status: dict[str, float]) -> list[str]:
        alerts: list[str] = []
        if status["utilization"] > 80:
            alerts.append("Budget utilization exceeded 80%.")
        if status["projected_spend"] > status["spent"] and status["remaining"] < 0:
            alerts.append("Projected month-end spend remains above budget.")
        return alerts
