from datetime import datetime

from .models import LedgerEntry


class Ledger:
    def __init__(self) -> None:
        self.entries: list[LedgerEntry] = []

    def record(self, account_id: str, kind: str, amount: float, memo: str) -> None:
        self.entries.append(LedgerEntry(
            timestamp=datetime.now(),
            account_id=account_id,
            kind=kind,
            amount=amount,
            memo=memo,
        ))

    def for_account(self, account_id: str) -> list[LedgerEntry]:
        return [e for e in self.entries if e.account_id == account_id]
