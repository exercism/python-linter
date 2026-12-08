from datetime import datetime, timedelta
def add(moment):
    duration = timedelta(seconds = 1_000_000_000)
    new_date_time = moment + duration
    return new_date_time
