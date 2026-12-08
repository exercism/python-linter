def leap_year(year):
    """
    This function calculates the given year to identify if it's a leap year or not.

    Parameters:
        year (int) - the number to check if a leap year

    Calculation:
        A year is identified a leap year if:
            - Divisible by 4
            - Divisible by 400

    Output:
        boolean
    """

    if isinstance(year, int):
        ValueError(f"The year - {year} - is not of type integer. ")
    
    if year <= 0:
        ValueError(f"The year - {year} - is invalid. The passed integer should be greater than 0")

    
    is_leap_year = False
    is_divisible_by_hundred = (year % 100) == 0

    if is_divisible_by_hundred:
        if (year % 400) == 0:
            is_leap_year = True
    elif (year % 4) == 0:
        is_leap_year = True

    return is_leap_year

