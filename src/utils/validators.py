from __future__ import annotations

from datetime import datetime


def require_non_empty(text: str, field_name: str) -> str:
    value = text.strip()
    if not value:
        raise ValueError(f"{field_name} cannot be empty")
    return value


def require_positive_amount(value: float, field_name: str) -> float:
    if value <= 0:
        raise ValueError(f"{field_name} must be positive")
    return value


def require_supported_currency(currency: str, supported: tuple[str, ...]) -> str:
    if currency not in supported:
        raise ValueError(f"Unsupported currency '{currency}'")
    return currency


def validate_transaction_payload(payload: dict[str, object]) -> dict[str, object]:
    required = ("tx_id", "timestamp", "amount", "merchant", "category", "channel")
    for key in required:
        if key not in payload:
            raise ValueError(f"Missing transaction field: {key}")
    require_non_empty(str(payload["merchant"]), "merchant")
    require_non_empty(str(payload["category"]), "category")
    require_non_empty(str(payload["channel"]), "channel")
    parse_iso_datetime(str(payload["timestamp"]))
    return payload


def parse_iso_datetime(value: str) -> datetime:
    return datetime.fromisoformat(value)
