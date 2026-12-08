def leap_year(year):
    if year % 100 == 0 and year % 400 == 0:
        return True
    elif year % 2 == 0 and year % 4 != 0:
        return False
    elif year % 100 == 0 and year % 400 != 0:
        return False
    elif year % 100 == 0 and year % 3 != 0:
        return False
    elif year % 200 == 0 and year % 400 != 0:
        return False
    elif year % 4 == 0:
        return True
    elif year % 4 != 0:
        return False
        