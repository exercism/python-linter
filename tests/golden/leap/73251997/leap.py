def leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    for year, in leap_year():
        if leap_year(year):
            print(year, "is a leap year.")
        else:
            print(year, "is not a leap year.")
leap_year(2024)
    
    
