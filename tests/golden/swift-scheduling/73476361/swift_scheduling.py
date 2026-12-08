import calendar
from datetime import datetime, timedelta, date

def _at_time(dt: datetime, hour: int) -> datetime:
    return dt.replace(hour=hour, minute=0, second=0, microsecond=0)

def _first_workday(year: int, month: int) -> datetime:
    d = date(year, month, 1)
    while d.weekday() >= 5:
        d += timedelta(days=1)
    return datetime(d.year, d.month, d.day, 8, 0, 0)

def _last_workday(year: int, quarter: int) -> datetime:
    end_month = quarter * 3
    last_day = calendar.monthrange(year, end_month)[1]
    d = date(year, end_month, last_day)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return datetime(d.year, d.month, d.day, 8, 0, 0)

def delivery_date(start: str, description: str) -> str:
    dt = datetime.fromisoformat(start)

    if description == "NOW":
        delivery = dt + timedelta(hours=2)

    elif description == "ASAP":
        if dt.hour < 13:
            delivery = _at_time(dt, 17)
        else:
            delivery = _at_time(dt + timedelta(days=1), 13)

    elif description == "EOW":
        wd = dt.weekday()
        if wd in {0, 1, 2}:
            delivery = _at_time(dt + timedelta(days=4-wd), 17)
        elif wd in {3, 4}:
            delivery = _at_time(dt + timedelta(days=6-wd), 20)
    
    elif description.endswith("M"): 
        month = int(description[:-1])
        if dt.month < month:
            delivery = _first_workday(dt.year, month)
        else:
            delivery = _first_workday(dt.year+1, month)

    elif description.startswith("Q"):
        quarter = int(description[1:])
        if (dt.month - 1) // 3 + 1 <= quarter:
            delivery = _last_workday(dt.year, quarter)
        else:
            delivery = _last_workday(dt.year+1, quarter)

    return delivery.isoformat()