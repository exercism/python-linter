def delivery_date(start, description):
    pass

from datetime import timedelta
import re


def delivery_date(start, description):
    if description == "NOW":
        return start + timedelta(hours=2)

    if description == "ASAP":
        if start.hour < 13:
            return start.replace(hour=17, minute=0, second=0, microsecond=0)
        tomorrow = start + timedelta(days=1)
        return tomorrow.replace(hour=13, minute=0, second=0, microsecond=0)

    if description == "EOW":
        if start.weekday() <= 2:
            days = 4 - start.weekday()
            day = start + timedelta(days=days)
            return day.replace(hour=17, minute=0, second=0, microsecond=0)
        days = 6 - start.weekday()
        day = start + timedelta(days=days)
        return day.replace(hour=20, minute=0, second=0, microsecond=0)

    month_match = re.fullmatch(r"(\d+)M", description)
    quarter_match = re.fullmatch(r"Q(\d+)", description)

    if month_match:
        month = int(month_match.group(1))
        if not 1 <= month <= 12:
            raise ValueError("invalid month")

        year = start.year
        if month <= start.month:
            year += 1

        day = __import__("datetime").date(year, month, 1)
        while day.weekday() >= 5:
            day += timedelta(days=1)

        return start.replace(
            year=day.year, month=day.month, day=day.day,
            hour=8, minute=0, second=0, microsecond=0
        )

    if quarter_match:
        quarter = int(quarter_match.group(1))
        if not 1 <= quarter <= 4:
            raise ValueError("invalid quarter")

        year = start.year
        if quarter < (start.month - 1) // 3 + 1:
            year += 1

        month = quarter * 3
        if month == 12:
            day = start.replace(
                year=year, month=12, day=31,
                hour=8, minute=0, second=0, microsecond=0
            )
        else:
            day = start.replace(
                year=year, month=month + 1, day=1,
                hour=8, minute=0, second=0, microsecond=0
            ) - timedelta(days=1)

        while day.weekday() >= 5:
            day -= timedelta(days=1)

        return day.replace(hour=8, minute=0, second=0, microsecond=0)

    raise ValueError("invalid description")
    
from datetime import datetime, timedelta
import re
import calendar


def delivery_date(start, description):
    start = datetime.fromisoformat(start)

    if description == "NOW":
        result = start + timedelta(hours=2)

    elif description == "ASAP":
        if start.hour < 13:
            result = start.replace(hour=17, minute=0, second=0, microsecond=0)
        else:
            result = (start + timedelta(days=1)).replace(
                hour=13, minute=0, second=0, microsecond=0
            )

    elif description == "EOW":
        if start.weekday() <= 2:
            days = 4 - start.weekday()
            hour = 17
        else:
            days = 6 - start.weekday()
            hour = 20

        result = (start + timedelta(days=days)).replace(
            hour=hour, minute=0, second=0, microsecond=0
        )

    elif re.fullmatch(r"\d+M", description):
        month = int(description[:-1])
        if not 1 <= month <= 12:
            raise ValueError("invalid month")

        year = start.year
        if month <= start.month:
            year += 1

        result = datetime(year, month, 1, 8)
        while result.weekday() >= 5:
            result += timedelta(days=1)

    elif re.fullmatch(r"Q\d+", description):
        quarter = int(description[1:])
        if not 1 <= quarter <= 4:
            raise ValueError("invalid quarter")

        current_quarter = (start.month - 1) // 3 + 1
        year = start.year

        if quarter < current_quarter:
            year += 1

        month = quarter * 3
        last_day = calendar.monthrange(year, month)[1]
        result = datetime(year, month, last_day, 8)

        while result.weekday() >= 5:
            result -= timedelta(days=1)

    else:
        raise ValueError("invalid description")

    return result.strftime("%Y-%m-%dT%H:%M:%S")

