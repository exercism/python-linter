import datetime as dt
"""add gigaseconds"""
def add(moment):
    """add gigaseconds"""
    giga_seconds = 1_000_000_000
    return moment + dt.timedelta(seconds = giga_seconds)
