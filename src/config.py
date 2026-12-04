from __future__ import annotations

APP_NAME = "FinGuard-Ledger"
DEFAULT_CURRENCY = "USD"
SUPPORTED_CURRENCIES = ("USD", "EUR", "INR")
FRAUD_RULES = {
    "single_tx_limit": 1500.0,
    "zscore_threshold": 2.2,
    "merchant_velocity": 3,
}


def get_default_categories() -> list[str]:
    return ["Food", "Travel", "Utilities", "Shopping", "Health", "Income"]


def demo_seed() -> int:
    return 17


def app_metadata() -> dict[str, str]:
    return {
        "name": APP_NAME,
        "purpose": "Personal finance analytics and fraud demo engine.",
        "default_currency": DEFAULT_CURRENCY,
    }


def max_demo_transactions() -> int:
    return 12
