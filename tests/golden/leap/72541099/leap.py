def leap_year(year):
    """
    Output whether a given year is a leap year or not.
    Returns True if the year is a leap year or False if it isn't.
    """
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False

    
    
    if True:
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")