from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class Transaction:
    tx_id: str
    account_id: str
    timestamp: datetime
    amount: float
    merchant: str
    category: str
    channel: str
    notes: str = ""
    tags: list[str] = field(default_factory=list)

    @property
    def is_debit(self) -> bool:
        return self.amount < 0

    @property
    def is_credit(self) -> bool:
        return self.amount > 0


def make_transaction(
    tx_id: str,
    account_id: str,
    timestamp: datetime,
    amount: float,
    merchant: str,
    category: str,
    channel: str,
    notes: str = "",
) -> Transaction:
    return Transaction(
        tx_id=tx_id,
        account_id=account_id,
        timestamp=timestamp,
        amount=amount,
        merchant=merchant,
        category=category,
        channel=channel,
        notes=notes,
    )
