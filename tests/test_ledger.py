from bank.models import AccountType
from bank.service import BankService


def test_ledger_records_deposit_and_withdrawal():
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING, 100)
    svc.deposit(acct.account_id, 50)
    svc.withdraw(acct.account_id, 30)

    entries = svc.ledger.for_account(acct.account_id)
    assert [e.kind for e in entries] == ["credit", "credit", "debit"]


def test_ledger_records_transfer():
    svc = BankService()
    alice = svc.open_account("Alice", AccountType.CHECKING, 100)
    bob = svc.open_account("Bob", AccountType.CHECKING, 0)
    svc.transfer(alice.account_id, bob.account_id, 40)

    alice_entries = svc.ledger.for_account(alice.account_id)
    bob_entries = svc.ledger.for_account(bob.account_id)
    assert [e.kind for e in alice_entries] == ["credit", "debit"]
    assert [e.kind for e in bob_entries] == ["credit"]
