import calendar
from datetime import date, timedelta

WEEKDAYS = {
    "Monday": 0,
    "Tuesday": 1,
    "Wednesday": 2,
    "Thursday": 3,
    "Friday": 4,
    "Saturday": 5,
    "Sunday": 6,
}


class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.
    """

    def __init__(self, message="That day does not exist."):
        super().__init__(message)
        self.message = message


def meetup(year, month, week, day_of_week):
    target_weekday = WEEKDAYS[day_of_week]
    _, days_in_month = calendar.monthrange(year, month)

    if week == "teenth":
        candidates = [
            date(year, month, day)
            for day in range(13, 20)
            if date(year, month, day).weekday() == target_weekday
        ]
        return candidates[0]

    matching_days = [
        date(year, month, day)
        for day in range(1, days_in_month + 1)
        if date(year, month, day).weekday() == target_weekday
    ]

    if week == "last":
        return matching_days[-1]

    ordinals = {
        "first": 1,
        "second": 2,
        "third": 3,
        "fourth": 4,
        "fifth": 5,
    }
    if week in ordinals:
        index = ordinals[week] - 1
        if index >= len(matching_days):
            raise MeetupDayException("That day does not exist.")
        return matching_days[index]

    raise MeetupDayException("That day does not exist.")