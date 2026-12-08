
from datetime import datetime, timedelta
import calendar
import re


def delivery_date(start, description):
    meeting = datetime.fromisoformat(start)

    # NOW: two hours after the meeting starts
    if description == "NOW":
        result = meeting + timedelta(hours=2)

    # ASAP: today at 17:00 or tomorrow at 13:00
    elif description == "ASAP":
        if meeting.hour < 13:
            result = meeting.replace(
                hour=17, minute=0, second=0, microsecond=0
            )
        else:
            tomorrow = meeting + timedelta(days=1)
            result = tomorrow.replace(
                hour=13, minute=0, second=0, microsecond=0
            )

    # EOW: Friday at 17:00 or Sunday at 20:00
    elif description == "EOW":
        weekday = meeting.weekday()

        if weekday <= 2:  # Monday, Tuesday, Wednesday
            days_ahead = 4 - weekday
            hour = 17
        else:  # Thursday, Friday, Saturday, Sunday
            days_ahead = 6 - weekday
            hour = 20

        target_date = meeting + timedelta(days=days_ahead)
        result = target_date.replace(
            hour=hour, minute=0, second=0, microsecond=0
        )

    # N-th month
    elif re.fullmatch(r"\d{1,2}M", description):
        month = int(description[:-1])

        if not 1 <= month <= 12:
            raise ValueError("unknown description")

        year = meeting.year if meeting.month < month else meeting.year + 1

        result = datetime(year, month, 1, 8)

        # Move forward if the first day is Saturday or Sunday
        while result.weekday() >= 5:
            result += timedelta(days=1)

    # N-th quarter
    elif re.fullmatch(r"Q\d+", description):
        quarter = int(description[1:])

        if not 1 <= quarter <= 4:
            raise ValueError("unknown description")

        current_quarter = (meeting.month - 1) // 3 + 1

        year = (
            meeting.year
            if current_quarter <= quarter
            else meeting.year + 1
        )

        # Last month of the quarter
        last_month = quarter * 3

        # Last day of that month
        last_day = calendar.monthrange(year, last_month)[1]

        result = datetime(year, last_month, last_day, 8)

        # Move backward if the last day is Saturday or Sunday
        while result.weekday() >= 5:
            result -= timedelta(days=1)

    else:
        raise ValueError("unknown description")

    return result.isoformat(timespec="seconds")
