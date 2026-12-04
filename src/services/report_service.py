from __future__ import annotations

import json
from datetime import datetime

from src.models.account import Account
from src.models.transaction import Transaction
from src.utils.currency import format_money


def to_serializable_status(status: dict[str, float]) -> dict[str, float]:
    return {k: round(v, 2) for k, v in status.items()}


def markdown_table(headers: list[str], rows: list[list[str]]) -> str:
    line = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join(["---"] * len(headers)) + " |"
    body = ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join([line, sep, *body])


class ReportService:
    def build_console_report(
        self,
        account: Account,
        transactions: list[Transaction],
        budget_status: dict[str, float],
        fraud_alerts: list[str],
    ) -> str:
        rows = [
            ["Spent", format_money(budget_status["spent"], account.currency)],
            ["Remaining", format_money(budget_status["remaining"], account.currency)],
            ["Projected", format_money(budget_status["projected_spend"], account.currency)],
            ["Utilization", f"{budget_status['utilization']:.1f}%"],
        ]
        report_parts = [
            f"FinGuard Ledger Report for {account.owner_name}",
            f"Generated: {datetime.utcnow().isoformat()}Z",
            markdown_table(["Metric", "Value"], rows),
            f"Transaction count: {len(transactions)}",
        ]
        if fraud_alerts:
            report_parts.append("Fraud alerts:")
            report_parts.extend([f"- {alert}" for alert in fraud_alerts])
        else:
            report_parts.append("Fraud alerts: none")
        return "\n\n".join(report_parts)

    def export_json_report(
        self,
        account: Account,
        budget_status: dict[str, float],
        fraud_alerts: list[str],
    ) -> str:
        payload = {
            "account_id": account.account_id,
            "owner": account.owner_name,
            "budget": to_serializable_status(budget_status),
            "fraud_alerts": fraud_alerts,
        }
        return json.dumps(payload, indent=2)
