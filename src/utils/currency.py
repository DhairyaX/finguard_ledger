from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP


def quantize_money(amount: float) -> float:
    value = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return float(value)


def format_money(amount: float, currency: str = "USD") -> str:
    rounded = quantize_money(amount)
    return f"{currency} {rounded:,.2f}"


def to_minor_units(amount: float) -> int:
    return int(round(quantize_money(amount) * 100))


def from_minor_units(minor_units: int) -> float:
    return quantize_money(minor_units / 100.0)
