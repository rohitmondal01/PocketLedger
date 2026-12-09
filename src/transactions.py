"""Transaction operations and input validation."""
from src.database import add_transaction, get_all_transactions, get_totals


def validate_amount(value):
    """Convert user input to a positive amount with at most two decimal places."""
    try:
        amount = float(value)
    except (TypeError, ValueError):
        raise ValueError("Please enter a valid number, such as 250 or 250.50.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    if not amount < float("inf"):
        raise ValueError("Please enter a finite amount.")
    if round(amount, 2) != amount:
        raise ValueError("Please enter no more than two decimal places.")
    return round(amount, 2)


def record_income(amount, description, db_path=None):
    if db_path is None:
        return add_transaction("income", amount, description)
    return add_transaction("income", amount, description, db_path)


def record_expense(amount, description, db_path=None):
    if db_path is None:
        return add_transaction("expense", amount, description)
    return add_transaction("expense", amount, description, db_path)


def list_transactions(db_path=None):
    return get_all_transactions() if db_path is None else get_all_transactions(db_path)


def current_balance(db_path=None):
    totals = get_totals() if db_path is None else get_totals(db_path)
    return totals["balance"]
