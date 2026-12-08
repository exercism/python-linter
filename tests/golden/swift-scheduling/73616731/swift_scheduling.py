"""Module for converting delivery descriptions into dates."""

from datetime import datetime, timedelta

def delivery_date(start, description):
    """Calculate the delivery date from a scheduling description."""

    start = datetime.fromisoformat(start)

    if description == "NOW":
        deadline = start + timedelta(hours=2)
        return deadline.isoformat()

    if description == "ASAP":
        if start.hour < 13:
            deadline = start.replace(
                hour=17, minute=0, second=0, microsecond=0
            )
        else:
            tomorrow = start + timedelta(days=1)
            deadline = tomorrow.replace(
                hour=13, minute=0, second=0, microsecond=0
            )

        return deadline.isoformat()

    if description == "EOW":
        if start.weekday() <= 2:
            days_until_deadline = 4 - start.weekday()
            deadline = start + timedelta(days=days_until_deadline)
            deadline = deadline.replace(
                hour=17, minute=0, second=0, microsecond=0
            )
        else:
            days_until_deadline = 6 - start.weekday()
            deadline = start + timedelta(days=days_until_deadline)
            deadline = deadline.replace(
                hour=20, minute=0, second=0, microsecond=0
            )

        return deadline.isoformat()

    if description.endswith("M"):
        target_month = int(description[:-1])

        target_year = start.year
        if start.month >= target_month:
            target_year += 1

        deadline = start.replace(
            year=target_year,
            month=target_month,
            day=1,
            hour=8,
            minute=0,
            second=0,
            microsecond=0
        )

        while deadline.weekday() >= 5:
            deadline += timedelta(days=1)

        return deadline.isoformat()

    if description.startswith("Q"):
        target_quarter = int(description[1:])
        current_quarter = (start.month - 1) // 3 + 1

        target_year = start.year
        if current_quarter > target_quarter:
            target_year += 1

        last_month = target_quarter * 3

        if last_month == 12:
            deadline = datetime(target_year + 1, 1, 1, 8)
        else:
            deadline = datetime(
                target_year, last_month + 1, 1, 8
            )

        deadline -= timedelta(days=1)

        while deadline.weekday() >= 5:
            deadline -= timedelta(days=1)

        return deadline.isoformat()

    raise ValueError("Invalid delivery description.")