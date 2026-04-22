"""Tiny demo of the service. Run with `python -m bank.cli`."""
from .models import AccountType
from .service import BankService


def main() -> None:
    svc = BankService()
    alice = svc.open_account("Alice", AccountType.CHECKING, 1000)
    bob = svc.open_account("Bob", AccountType.CHECKING, 500)

    svc.deposit(alice.account_id, 200)
    svc.transfer(alice.account_id, bob.account_id, 300)
    svc.charge_monthly_fees()

    print(f"{'owner':<15} {'id':<10} {'balance':>10}")
    for acct in svc.accounts.values():
        print(f"{acct.owner:<15} {acct.account_id:<10} ${acct.balance:>9.2f}")


if __name__ == "__main__":
    main()
