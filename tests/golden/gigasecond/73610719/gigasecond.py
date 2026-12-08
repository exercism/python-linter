import datetime as dt
"""adds gigaseconds to datetime"""
def add(moment):
    """adds gigaseconds to datetime"""
    giga_seconds = 1_000_000_000
    return moment + dt.timedelta(seconds = giga_seconds)
