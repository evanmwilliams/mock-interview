from .fees import monthly_fee
from .ledger import Ledger
from .models import Account, AccountStatus, AccountType, Transfer


class BankError(Exception):
    pass


class AccountNotFoundError(BankError):
    pass


class AccountNotActiveError(BankError):
    pass


class InsufficientFundsError(BankError):
    pass


class BatchError(BankError):
    pass


class BankService:
    def __init__(self) -> None:
        self.accounts: dict[str, Account] = {}
        self.ledger = Ledger()
        self._next_id = 1

    def open_account(
        self,
        owner: str,
        account_type: AccountType,
        initial_deposit: float = 0.0,
    ) -> Account:
        acct_id = f"acct_{self._next_id:04d}"
        self._next_id += 1
        acct = Account(
            account_id=acct_id,
            owner=owner,
            account_type=account_type,
            balance=initial_deposit,
        )
        self.accounts[acct_id] = acct
        if initial_deposit > 0:
            self.ledger.record(acct_id, "credit", initial_deposit, "initial deposit")
        return acct

    def freeze(self, account_id: str) -> None:
        acct = self._require_account(account_id)
        acct.status = AccountStatus.FROZEN

    def deposit(self, account_id: str, amount: float) -> None:
        acct = self._require_active(account_id)
        acct.balance += amount
        self.ledger.record(account_id, "credit", amount, "deposit")

    def withdraw(self, account_id: str, amount: float) -> None:
        acct = self._require_active(account_id)
        if acct.balance < amount:
            raise InsufficientFundsError(
                f"{account_id} balance ${acct.balance} < ${amount}"
            )
        acct.balance -= amount
        self.ledger.record(account_id, "debit", amount, "withdrawal")

    def transfer(self, source_id: str, destination_id: str, amount: float) -> None:
        source = self._require_active(source_id)
        if source.balance < amount:
            raise InsufficientFundsError(
                f"{source_id} balance ${source.balance} < ${amount}"
            )

        source.balance -= amount
        self.ledger.record(
            source_id, "debit", amount, f"transfer to {destination_id}"
        )

        dest = self._require_active(destination_id)
        dest.balance += amount
        self.ledger.record(
            destination_id, "credit", amount, f"transfer from {source_id}"
        )

    def charge_monthly_fees(self) -> None:
        for acct in self.accounts.values():
            if acct.status != AccountStatus.ACTIVE:
                continue
            fee = monthly_fee(acct)
            if fee > 0:
                acct.balance -= fee
                self.ledger.record(
                    acct.account_id, "fee", fee, "monthly maintenance"
                )

    def batch_transfer(self, transfers: list[Transfer]) -> None:
        """
        Execute a set of transfers that may depend on each other.

        Each Transfer may declare `depends_on`: a list of transfer_ids
        from the same batch that must execute before it (typically
        because this transfer's source account is funded by an earlier
        transfer in the batch).

        TODO (part 2): implement.
            - Order the transfers so every dependency runs first.
            - Raise BatchError on cycles.
        """
        raise NotImplementedError("batch_transfer is not yet implemented")

    def _require_account(self, account_id: str) -> Account:
        if account_id not in self.accounts:
            raise AccountNotFoundError(f"No account {account_id}")
        return self.accounts[account_id]

    def _require_active(self, account_id: str) -> Account:
        acct = self._require_account(account_id)
        if acct.status != AccountStatus.ACTIVE:
            raise AccountNotActiveError(
                f"Account {account_id} is {acct.status.value}"
            )
        return acct
