"""Daily, weekly and monthly financial reports."""
from datetime import date, datetime, timedelta
from src.database import get_transactions_between, get_totals


def date_range_for(period, today=None):
    """Return ISO start/end timestamps; end is exclusive."""
    today = today or date.today()
    if period == "daily":
        start_day = today
        end_day = today + timedelta(days=1)
    elif period == "weekly":
        start_day = today - timedelta(days=today.weekday())
        end_day = start_day + timedelta(days=7)
    elif period == "monthly":
        start_day = today.replace(day=1)
        if start_day.month == 12:
            end_day = date(start_day.year + 1, 1, 1)
        else:
            end_day = date(start_day.year, start_day.month + 1, 1)
    else:
        raise ValueError("Period must be daily, weekly or monthly.")
    return (
        datetime.combine(start_day, datetime.min.time()).isoformat(sep=" "),
        datetime.combine(end_day, datetime.min.time()).isoformat(sep=" ")
    )


def build_report(period, db_path=None, today=None):
    start, end = date_range_for(period, today)
    if db_path is None:
        totals = get_totals(start=start, end=end)
        transactions = get_transactions_between(start, end)
    else:
        totals = get_totals(db_path, start, end)
        transactions = get_transactions_between(start, end, db_path)
    return {"period": period, "start": start, "end": end,
            "totals": totals, "transactions": transactions}
