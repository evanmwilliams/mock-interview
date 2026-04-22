from bank.models import AccountType
from bank.service import BankService


def test_fee_low_balance():
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING, 500.00)
    svc.charge_monthly_fees()
    assert acct.balance == 485.00  # 500 - 15


def test_fee_mid_balance():
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING, 5000.00)
    svc.charge_monthly_fees()
    assert acct.balance == 4995.00  # 5000 - 5


def test_no_fee_at_ten_thousand_threshold():
    """
    Support ticket from Carol D.:
        "I keep exactly $10,000 in checking specifically to avoid the
         $5 maintenance fee (per your terms of service). You're
         charging me anyway."
    """
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING, 10000.00)
    svc.charge_monthly_fees()
    assert acct.balance == 10000.00


def test_no_fee_high_balance():
    svc = BankService()
    acct = svc.open_account("Alice", AccountType.CHECKING, 50000.00)
    svc.charge_monthly_fees()
    assert acct.balance == 50000.00
