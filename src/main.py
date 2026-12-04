from __future__ import annotations

from datetime import datetime, timedelta

from src.config import FRAUD_RULES, SUPPORTED_CURRENCIES, app_metadata
from src.models.account import Account, make_demo_account
from src.services.auth_service import AuthService
from src.services.budget_service import BudgetService, group_spend_by_category
from src.services.fraud_detector import FraudDetector
from src.services.report_service import ReportService
from src.storage.ledger_repository import LedgerRepository, load_transactions_from_dicts
from src.utils.validators import require_supported_currency, validate_transaction_payload


def build_demo_dataset(now: datetime) -> list[dict[str, object]]:
    return [
        {
            "tx_id": "tx-001",
            "timestamp": (now - timedelta(days=5)).isoformat(),
            "amount": -42.40,
            "merchant": "Bean Street Cafe",
            "category": "Food",
            "channel": "card",
        },
        {
            "tx_id": "tx-002",
            "timestamp": (now - timedelta(days=4)).isoformat(),
            "amount": -220.00,
            "merchant": "Northline Fuel",
            "category": "Travel",
            "channel": "card",
        },
        {
            "tx_id": "tx-003",
            "timestamp": (now - timedelta(days=3)).isoformat(),
            "amount": -1899.00,
            "merchant": "Tech Market Plaza",
            "category": "Shopping",
            "channel": "card",
        },
        {
            "tx_id": "tx-004",
            "timestamp": (now - timedelta(days=2)).isoformat(),
            "amount": 3100.00,
            "merchant": "Employer Payroll",
            "category": "Income",
            "channel": "bank",
        },
        {
            "tx_id": "tx-005",
            "timestamp": (now - timedelta(days=1)).isoformat(),
            "amount": -14.20,
            "merchant": "Bean Street Cafe",
            "category": "Food",
            "channel": "card",
        },
        {
            "tx_id": "tx-006",
            "timestamp": now.isoformat(),
            "amount": -12.90,
            "merchant": "Bean Street Cafe",
            "category": "Food",
            "channel": "card",
        },
    ]


def ingest_demo_transactions(repo: LedgerRepository, account: Account) -> None:
    payloads = build_demo_dataset(datetime.utcnow())
    for payload in payloads:
        validate_transaction_payload(payload)
    rows = load_transactions_from_dicts(account.account_id, payloads)
    for tx in rows:
        repo.add_transaction(tx)


def run_pipeline(repo: LedgerRepository, account: Account) -> tuple[str, str]:
    transactions = repo.list_transactions(account.account_id)
    budget_service = BudgetService()
    budget_status = budget_service.build_budget_status(
        account=account,
        transactions=transactions,
        day_of_month=max(1, datetime.utcnow().day),
        days_in_month=30,
    )
    category_spend = group_spend_by_category(transactions)
    budget_status["category_count"] = float(len(category_spend))

    detector = FraudDetector(
        single_tx_limit=FRAUD_RULES["single_tx_limit"],
        zscore_threshold=FRAUD_RULES["zscore_threshold"],
    )
    alerts = detector.analyze(transactions)

    report_service = ReportService()
    text_report = report_service.build_console_report(account, transactions, budget_status, alerts)
    json_report = report_service.export_json_report(account, budget_status, alerts)
    return text_report, json_report


def print_welcome() -> None:
    meta = app_metadata()
    print(f"{meta['name']} :: {meta['purpose']}")


def main() -> None:
    print_welcome()
    require_supported_currency("USD", SUPPORTED_CURRENCIES)

    auth = AuthService()
    auth.register("demo-user", "1234")
    token = auth.login("demo-user", "1234")
    if not auth.validate_token(token):
        raise RuntimeError("Authentication failed unexpectedly")

    repo = LedgerRepository()
    account = make_demo_account()
    repo.add_account(account)
    ingest_demo_transactions(repo, account)

    text_report, json_report = run_pipeline(repo, account)
    print()
    print(text_report)
    print()
    print("JSON Summary:")
    print(json_report)


if __name__ == "__main__":
    main()
