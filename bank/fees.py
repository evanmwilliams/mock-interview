from .models import Account


def monthly_fee(account: Account) -> float:
    """
    Tiered monthly maintenance fee.

        balance < $1,000             -> $15.00
        $1,000 <= balance < $10,000  -> $5.00
        balance >= $10,000           -> $0.00
    """
    if account.balance < 1000:
        return 15.0
    if account.balance > 10000:
        return 0.0
    return 5.0
