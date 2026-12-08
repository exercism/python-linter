import datetime, calendar

# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message

MON, TUE, WED, THU, FRI, SAT, SUN, weeks = *range(7), {'first': 1, 'second': 2, 'third': 3, 'fourth': 4, 'fifth': 5}

def meetup(year, month, week, day_of_week):
    try:
        if week in weeks: # first - fifth
            count = 0
            for day in range(1, calendar.monthrange(year, month)[1] + 1):
                if datetime.date(year, month, day).strftime('%A') == day_of_week:
                    count += 1
                    if count == weeks[week]: 
                        return datetime.date(year, month, day)
            raise ValueError
        elif week == 'last':
            for day in range(calendar.monthrange(year, month)[1], 0, -1):
                if datetime.date(year, month, day).strftime('%A') == day_of_week:
                    return datetime.date(year, month, day)
        elif week == 'teenth':
            for day in range(13, 20):
                if datetime.date(year, month, day).strftime('%A') == day_of_week:
                    return datetime.date(year, month, day)
    except ValueError as error:
        raise MeetupDayException('That day does not exist.') from error