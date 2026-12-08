
import calendar
from datetime import date


class MeetupDayException(ValueError):
    """Raised when the requested meetup date does not exist."""
    pass


def meetup(year, month, week, day_of_week):
    weekdays = {
        "Monday": 0,
        "Tuesday": 1,
        "Wednesday": 2,
        "Thursday": 3,
        "Friday": 4,
        "Saturday": 5,
        "Sunday": 6
    }

    if day_of_week not in weekdays:
        raise MeetupDayException("Invalid weekday.")

    weekday = weekdays[day_of_week]

    month_calendar = calendar.monthcalendar(year, month)

    dates = [
        row[weekday]
        for row in month_calendar
        if row[weekday] != 0
    ]

    if week == "teenth":
        for day in dates:
            if 13 <= day <= 19:
                return date(year, month, day)

    else:
        positions = {
            "first": 0,
            "second": 1,
            "third": 2,
            "fourth": 3,
            "fifth": 4,
            "last": -1
        }

        if week not in positions:
            raise MeetupDayException("Invalid week descriptor.")

        try:
            day = dates[positions[week]]
            return date(year, month, day)
        except IndexError:
            raise MeetupDayException("That day does not exist.")

