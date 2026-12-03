from datetime import UTC, date, datetime, time, timedelta

from sqlalchemy import and_, case, func, or_

from app.enums import TransactionSource

COLLECTION_SOURCES = [
    TransactionSource.PAYMENT,
    TransactionSource.BANK_INTEREST,
    TransactionSource.MISC_SALE,
]
EXPENSE_SOURCES = [
    TransactionSource.EXPENSE,
    TransactionSource.REFUND,
]

# ====================== DATE HELPERS =========================
def _month_range(year: int, month: int) -> tuple[date, date]:
    """Return (first day of month, first day of next month)."""
    start = date(year, month, 1)
    end = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
    return start, end


def _day_range(day: date) -> tuple[date, date]:
    """Return (the day, the following day)."""
    return day, day + timedelta(days=1)


def _start_of_day(d: date) -> datetime:
    return datetime.combine(d, time.min, tzinfo=UTC)


def _in_range(column, start, end):
    """start <= column < end"""
    return and_(column >= start, column < end)