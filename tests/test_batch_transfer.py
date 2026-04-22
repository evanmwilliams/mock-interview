"""
Part 2 tests. `batch_transfer` is not yet implemented; these will fail
until you build it out.
"""
import pytest

from bank.models import AccountType, Transfer
from bank.service import BankService, BatchError


def test_batch_transfer_payroll_then_rent_then_savings():
    """Payroll lands -> rent goes out -> leftover sweeps to savings."""
    svc = BankService()
    employer = svc.open_account("Employer", AccountType.CHECKING, 5000)
    alice = svc.open_account("Alice", AccountType.CHECKING, 0)
    landlord = svc.open_account("Landlord", AccountType.CHECKING, 0)
    savings = svc.open_account("Alice Savings", AccountType.SAVINGS, 0)

    transfers = [
        # Deliberately out of dependency order.
        Transfer("t3", alice.account_id, savings.account_id, 1000,
                 depends_on=["t2"]),
        Transfer("t1", employer.account_id, alice.account_id, 3000,
                 depends_on=[]),
        Transfer("t2", alice.account_id, landlord.account_id, 2000,
                 depends_on=["t1"]),
    ]
    svc.batch_transfer(transfers)

    assert employer.balance == 2000
    assert alice.balance == 0
    assert landlord.balance == 2000
    assert savings.balance == 1000


def test_batch_transfer_rejects_cycle():
    svc = BankService()
    a = svc.open_account("A", AccountType.CHECKING, 100)
    b = svc.open_account("B", AccountType.CHECKING, 100)

    transfers = [
        Transfer("t1", a.account_id, b.account_id, 50, depends_on=["t2"]),
        Transfer("t2", b.account_id, a.account_id, 50, depends_on=["t1"]),
    ]
    with pytest.raises(BatchError):
        svc.batch_transfer(transfers)


def test_batch_transfer_independent_transfers_both_execute():
    svc = BankService()
    a = svc.open_account("A", AccountType.CHECKING, 100)
    b = svc.open_account("B", AccountType.CHECKING, 0)
    c = svc.open_account("C", AccountType.CHECKING, 100)
    d = svc.open_account("D", AccountType.CHECKING, 0)

    transfers = [
        Transfer("t1", a.account_id, b.account_id, 25, depends_on=[]),
        Transfer("t2", c.account_id, d.account_id, 40, depends_on=[]),
    ]
    svc.batch_transfer(transfers)
    assert a.balance == 75
    assert b.balance == 25
    assert c.balance == 60
    assert d.balance == 40
