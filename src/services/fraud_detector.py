from __future__ import annotations

from math import sqrt

from src.models.transaction import Transaction


def zscore(values: list[float]) -> list[float]:
    if not values:
        return []
    mean_value = sum(values) / len(values)
    variance = sum((x - mean_value) ** 2 for x in values) / len(values)
    std_dev = sqrt(variance)
    if std_dev == 0:
        return [0.0 for _ in values]
    return [(x - mean_value) / std_dev for x in values]


def merchant_velocity_flags(transactions: list[Transaction], threshold: int = 3) -> list[str]:
    merchant_hits: dict[str, int] = {}
    for tx in transactions:
        merchant_hits[tx.merchant] = merchant_hits.get(tx.merchant, 0) + 1
    return [f"High frequency with merchant: {m}" for m, n in merchant_hits.items() if n >= threshold]


class FraudDetector:
    def __init__(self, single_tx_limit: float = 1500.0, zscore_threshold: float = 2.2) -> None:
        self.single_tx_limit = single_tx_limit
        self.zscore_threshold = zscore_threshold

    def analyze(self, transactions: list[Transaction]) -> list[str]:
        alerts: list[str] = []
        debits = [abs(tx.amount) for tx in transactions if tx.amount < 0]
        debit_scores = zscore(debits)
        for tx, score in zip([t for t in transactions if t.amount < 0], debit_scores):
            if abs(tx.amount) >= self.single_tx_limit:
                alerts.append(f"Large debit detected: {tx.tx_id} ({abs(tx.amount):.2f})")
            if score >= self.zscore_threshold:
                alerts.append(f"Anomalous amount pattern: {tx.tx_id} (z={score:.2f})")
        alerts.extend(merchant_velocity_flags(transactions))
        return alerts
