from __future__ import annotations

from datetime import datetime

from src.models.account import Account
from src.models.transaction import Transaction, make_transaction


class LedgerRepository:
    def __init__(self) -> None:
        self._accounts: dict[str, Account] = {}
        self._transactions: list[Transaction] = []

    def add_account(self, account: Account) -> None:
        self._accounts[account.account_id] = account

    def get_account(self, account_id: str) -> Account:
        if account_id not in self._accounts:
            raise KeyError(f"Account not found: {account_id}")
        return self._accounts[account_id]

    def add_transaction(self, transaction: Transaction) -> None:
        self.get_account(transaction.account_id)
        self._transactions.append(transaction)

    def list_transactions(self, account_id: str) -> list[Transaction]:
        rows = [tx for tx in self._transactions if tx.account_id == account_id]
        return sorted(rows, key=_sort_key)

    def balance(self, account_id: str) -> float:
        account = self.get_account(account_id)
        tx_total = sum(tx.amount for tx in self.list_transactions(account_id))
        return account.opening_balance + tx_total


def _sort_key(transaction: Transaction) -> datetime:
    return transaction.timestamp


def build_repository_snapshot(repo: LedgerRepository, account_id: str) -> dict[str, object]:
    txs = repo.list_transactions(account_id)
    return {
        "account_id": account_id,
        "transaction_count": len(txs),
        "balance": repo.balance(account_id),
        "merchants": sorted({tx.merchant for tx in txs}),
    }


def load_transactions_from_dicts(
    account_id: str,
    payloads: list[dict[str, object]],
) -> list[Transaction]:
    rows: list[Transaction] = []
    for payload in payloads:
        rows.append(
            make_transaction(
                tx_id=str(payload["tx_id"]),
                account_id=account_id,
                timestamp=datetime.fromisoformat(str(payload["timestamp"])),
                amount=float(payload["amount"]),
                merchant=str(payload["merchant"]),
                category=str(payload["category"]),
                channel=str(payload["channel"]),
                notes=str(payload.get("notes", "")),
            )
        )
    return rows
