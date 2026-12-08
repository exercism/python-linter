def zero0_leap_year(year):
    if year % 100 == 0:
        return year % 400 == 0

    return True

def leap_year(year):
    return False if year % 4 is not 0 else (zero0_leap_year(year))
