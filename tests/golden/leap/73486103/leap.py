def leap_year(year):
    condition = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    return True if condition else False
