# checks: simplifiable-if-statement, simplifiable-if-expression, consider-using-min-builtin, consider-using-max-builtin
"""If statements and expressions that a boolean, min or max could replace."""


def is_even(number):
    if number % 2 == 0:  # [simplifiable-if-statement]
        return True
    else:
        return False


def is_odd(number):
    if number % 2 == 0:
        return False
    return True


def is_leap(year):
    if year % 4 == 0:  # [simplifiable-if-statement]
        leap = True
    else:
        leap = False
    if year % 100 == 0:
        leap = False
    elif year % 400 == 0:
        leap = True
    else:
        leap = False
    return leap


def labels(number):
    positive = True if number > 0 else False  # [simplifiable-if-expression]
    negative = False if number < 0 else True  # [simplifiable-if-expression]
    truthy = True if number else False  # [simplifiable-if-expression]
    named = "yes" if number else "no"
    return positive, negative, truthy, named


def clamp(value, low, high):
    if value < low:  # [consider-using-max-builtin]
        value = low
    if value > high:  # [consider-using-min-builtin]
        value = high
    if high < value:  # [consider-using-min-builtin]
        value = high
    if value > high:
        value = high
        print(value)
    if value > high:
        value = low
    return value
