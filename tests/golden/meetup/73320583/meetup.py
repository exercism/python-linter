import datetime, calendar

# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message

MON, TUE, WED, THU, FRI, SAT, SUN, weeks = *range(7), {'first': 0, 'second': 1, 'third': 2, 'fourth': 3, 'fifth': 4}

def meetup(year, month, week, day_of_week):
    try:
        if week in weeks: # first - fifth
            return [datetime.date(year, month, day) for day in range(1, calendar.monthrange(year, month)[1] + 1) if datetime.date(year, month, day).strftime('%A') == day_of_week][weeks[week]]
        elif week == 'last':
            return [datetime.date(year, month, day) for day in range(calendar.monthrange(year, month)[1], 0, -1) if datetime.date(year, month, day).strftime('%A') == day_of_week].pop(0)
        elif week == 'teenth':
            return [datetime.date(year, month, day) for day in range(13, 20) if datetime.date(year, month, day).strftime('%A') == day_of_week].pop()
    except (IndexError, ValueError) as error:
        raise MeetupDayException('That day does not exist.') from error