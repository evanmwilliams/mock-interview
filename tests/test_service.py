import pytest

from bank.models import AccountStatus, AccountType
from bank.service import (
    BankService,
    InsufficientFundsError,
)


def test_open_account():
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING, 100.00)
    assert acct.owner == "Alice"
    assert acct.balance == 100.00
    assert acct.status == AccountStatus.ACTIVE


def test_deposit_and_withdraw():
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING)
    svc.deposit(acct.account_id, 50.00)
    svc.withdraw(acct.account_id, 20.00)
    assert acct.balance == 30.00


def test_withdraw_insufficient_funds():
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING, 10.00)
    with pytest.raises(InsufficientFundsError):
        svc.withdraw(acct.account_id, 20.00)


def test_repeated_small_deposits_sum_exactly():
    """
    Support ticket from Alice W.:
        "I deposited a hundred dimes to round it off to ten dollars.
         My balance is $9.9999999... — where are my pennies?"
    """
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING)
    for _ in range(100):
        svc.deposit(acct.account_id, 0.10)
    assert acct.balance == 10.00


def test_transfer_basic():
    svc = BankService()
    alice = svc.open_account("Alice", AccountType.CHECKING, 100.00)
    bob = svc.open_account("Bob", AccountType.CHECKING, 0.00)
    svc.transfer(alice.account_id, bob.account_id, 30.00)
    assert alice.balance == 70.00
    assert bob.balance == 30.00


def test_transfer_insufficient_funds_leaves_balances_untouched():
    svc = BankService()
    alice = svc.open_account("Alice", AccountType.CHECKING, 10.00)
    bob = svc.open_account("Bob", AccountType.CHECKING, 0.00)
    with pytest.raises(InsufficientFundsError):
        svc.transfer(alice.account_id, bob.account_id, 50.00)
    assert alice.balance == 10.00
    assert bob.balance == 0.00
