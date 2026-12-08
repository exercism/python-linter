import datetime, calendar


class MeetupDayException(ValueError):
    pass


def meetup(year, month, week, day_of_week):
    weeks = {'last': -1, 'teenth': 0, 'first': 0, 'second': 1, 'third': 2, 'fourth': 3, 'fifth': 4}
    try:
        return [datetime.date(year, month, day) for day in range(1, calendar.monthrange(year, month)[1] + 1) if (week != 'teenth' and datetime.date(year, month, day).strftime('%A') == day_of_week) or (week == 'teenth' and day in range(13, 20) and datetime.date(year, month, day).strftime('%A') == day_of_week)][weeks[week]]
    
    except (IndexError, ValueError) as error:
        raise MeetupDayException('That day does not exist.') from error