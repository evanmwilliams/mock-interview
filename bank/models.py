from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class AccountType(Enum):
    CHECKING = "checking"
    SAVINGS = "savings"


class AccountStatus(Enum):
    ACTIVE = "active"
    FROZEN = "frozen"
    CLOSED = "closed"


@dataclass
class Account:
    account_id: str
    owner: str
    account_type: AccountType
    balance: float = 0.0
    status: AccountStatus = AccountStatus.ACTIVE


@dataclass
class Transfer:
    transfer_id: str
    source_id: str
    destination_id: str
    amount: float
    depends_on: list[str] = field(default_factory=list)


@dataclass
class LedgerEntry:
    timestamp: datetime
    account_id: str
    kind: str  # "credit" | "debit" | "fee"
    amount: float
    memo: str
