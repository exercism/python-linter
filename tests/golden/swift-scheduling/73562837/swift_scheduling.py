import calendar
from datetime import datetime, timedelta


def delivery_date(start, description):
    dt = datetime.fromisoformat(start)

    if description == "NOW":
        result = dt + timedelta(hours=2)

    elif description == "ASAP":
        if dt.hour < 13:
            result = dt.replace(hour=17, minute=0, second=0)
        else:
            result = (dt + timedelta(days=1)).replace(hour=13, minute=0, second=0)

    elif description == "EOW":
        weekday = dt.weekday()  # Monday=0 ... Sunday=6
        if weekday <= 2:  # Mon, Tue, Wed -> Friday at 17:00
            days_until_friday = 4 - weekday
            result = (dt + timedelta(days=days_until_friday)).replace(hour=17, minute=0, second=0)
        else:  # Thu, Fri -> Sunday at 20:00
            days_until_sunday = 6 - weekday
            result = (dt + timedelta(days=days_until_sunday)).replace(hour=20, minute=0, second=0)

    elif description.endswith("M"):
        target_month = int(description[:-1])
        year = dt.year if dt.month < target_month else dt.year + 1
        first_day = datetime(year, target_month, 1, 8, 0, 0)
        result = _next_workday(first_day)

    elif description.startswith("Q"):
        target_quarter = int(description[1:])
        current_quarter = (dt.month - 1) // 3 + 1
        year = dt.year if current_quarter <= target_quarter else dt.year + 1
        end_month = target_quarter * 3
        last_day_num = calendar.monthrange(year, end_month)[1]
        last_day = datetime(year, end_month, last_day_num, 8, 0, 0)
        result = _prev_workday(last_day)

    return result.isoformat()


def _next_workday(dt):
    while dt.weekday() >= 5:  # Saturday=5, Sunday=6
        dt += timedelta(days=1)
    return dt


def _prev_workday(dt):
    while dt.weekday() >= 5:
        dt -= timedelta(days=1)
    return dt
