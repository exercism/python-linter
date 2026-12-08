def delivery_date(start, description):
    pass

from datetime import datetime, timedelta


import calendar
import re
from datetime import datetime, timedelta


def _first_workday(year, month):
    day = datetime(year, month, 1)
    while day.weekday() >= 5:  # Saturday = 5, Sunday = 6
        day += timedelta(days=1)
    return day


def _last_workday(year, month):
    last = calendar.monthrange(year, month)[1]
    day = datetime(year, month, last)
    while day.weekday() >= 5:
        day -= timedelta(days=1)
    return day


def _compute(start, description):
    at_17 = dict(hour=17, minute=0, second=0, microsecond=0)

    if description == "NOW":
        return start + timedelta(hours=2)

    if description == "ASAP":
        if start.hour < 13:
            return start.replace(**at_17)
        return (start + timedelta(days=1)).replace(
            hour=13, minute=0, second=0, microsecond=0
        )

    if description == "EOW":
        weekday = start.weekday()  # Monday = 0 ... Sunday = 6
        if weekday <= 2:  # Monday to Wednesday -> Friday at 17:00
            return (start + timedelta(days=4 - weekday)).replace(**at_17)
        # Thursday or Friday -> Sunday at 20:00 (weekends are an assumption)
        return (start + timedelta(days=6 - weekday)).replace(
            hour=20, minute=0, second=0, microsecond=0
        )

    month_match = re.fullmatch(r"(\d+)M", description)
    if month_match:
        n = int(month_match.group(1))
        if not 1 <= n <= 12:
            raise ValueError(f"Invalid month in description: {description}")
        year = start.year if start.month < n else start.year + 1
        day = _first_workday(year, n)
        return day.replace(hour=8, tzinfo=start.tzinfo)

    quarter_match = re.fullmatch(r"Q(\d+)", description)
    if quarter_match:
        n = int(quarter_match.group(1))
        if not 1 <= n <= 4:
            raise ValueError(f"Invalid quarter in description: {description}")
        current_quarter = (start.month - 1) // 3 + 1
        year = start.year if current_quarter <= n else start.year + 1
        day = _last_workday(year, n * 3)
        return day.replace(hour=8, tzinfo=start.tzinfo)

    raise ValueError(f"Unsupported description: {description}")


def delivery_date(start, description):
    """Convert a delivery date description to a delivery date.

    `start` may be a datetime or an ISO 8601 string; the result has the same type.
    """
    if isinstance(start, str):
        return _compute(datetime.fromisoformat(start), description).isoformat()
    return _compute(start, description)
    