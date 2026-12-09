import pytest
from src.database import initialize_database, get_totals, get_all_transactions, add_transaction
from src.transactions import validate_amount
from src.reports import date_range_for
from datetime import date


def test_income_expense_balance(tmp_path):
    db = tmp_path / "test.db"
    initialize_database(db)
    add_transaction("income", 10000, "Sales", db)
    add_transaction("expense", 4000, "Stock purchase", db)
    assert get_totals(db)["income"] == 10000
    assert get_totals(db)["expense"] == 4000
    assert get_totals(db)["balance"] == 6000


def test_zero_balance(tmp_path):
    db = tmp_path / "test.db"
    initialize_database(db)
    add_transaction("income", 1000, "Sales", db)
    add_transaction("expense", 1000, "Shop costs", db)
    assert get_totals(db)["balance"] == 0


def test_data_persists(tmp_path):
    db = tmp_path / "test.db"
    initialize_database(db)
    add_transaction("income", 500, "Test sale", db)
    assert len(get_all_transactions(db)) == 1


@pytest.mark.parametrize("value", ["abc", "", "0", "-5"])
def test_invalid_amount(value):
    with pytest.raises(ValueError):
        validate_amount(value)


def test_amount_with_two_decimals():
    assert validate_amount("125.50") == 125.50


def test_rejects_more_than_two_decimals():
    with pytest.raises(ValueError):
        validate_amount("12.345")


def test_invalid_transaction_type(tmp_path):
    db = tmp_path / "test.db"
    initialize_database(db)
    with pytest.raises(ValueError):
        add_transaction("transfer", 100, "Invalid", db)


def test_week_starts_monday():
    start, end = date_range_for("weekly", date(2026, 12, 9))
    assert start.startswith("2026-12-07")
    assert end.startswith("2026-12-14")
