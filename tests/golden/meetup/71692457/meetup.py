from datetime import date
import calendar


# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


from datetime import date

def meetup(year, month, week, day_of_week):
    weekdays = {
        "Monday": calendar.MONDAY,
        "Tuesday": calendar.TUESDAY,
        "Wednesday": calendar.WEDNESDAY,
        "Thursday": calendar.THURSDAY,
        "Friday": calendar.FRIDAY,
        "Saturday": calendar.SATURDAY,
        "Sunday": calendar.SUNDAY,
    }

    target_weekday = weekdays[day_of_week]
    if target_weekday is None: raise ValueError(f'This day of week is invalid {day_of_week}')

    # How many days does this month have?
    days_in_month = calendar.monthrange(year, month)[1]

    # Collect every matching weekday in the month.
    matching_dates = []

    for day in range(1, days_in_month + 1):
        candidate = date(year, month, day)

        if candidate.weekday() == target_weekday:
            matching_dates.append(candidate)

    if week == "teenth":
        for candidate in matching_dates:
            if 13 <= candidate.day <= 19:
                return candidate

    if week == "last":
        return matching_dates[-1]

    week_numbers = {
        "first": 0,
        "second": 1,
        "third": 2,
        "fourth": 3,
        "fifth": 4,
    }

    index = week_numbers[week]

    try:
        return matching_dates[index]
    except IndexError:
        raise MeetupDayException("That day does not exist.")