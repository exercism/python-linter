# checks: no-else-return, no-else-raise, no-else-break, no-else-continue
"""Branches after a block that always leaves."""


def grade(score):
    if score >= 90:  # [no-else-return]
        return "A"
    elif score >= 80:
        return "B"
    else:
        return "C"


def check(value):
    if value < 0:  # [no-else-raise]
        raise ValueError("negative")
    else:
        print(value)
    if value > 100:
        print("big")
    else:
        if value == 0:
            return None
    return value


def first_even(numbers):
    for number in numbers:
        if number % 2 == 0:  # [no-else-break]
            break
        else:
            print(number)
    for number in numbers:
        if number % 2:  # [no-else-continue]
            continue
        elif number > 10:
            print(number)
    return numbers


def parse(text):
    try:  # [no-else-return]
        number = int(text)
    except ValueError:
        return None
    else:
        return number


def parse_with_cleanup(text):
    try:
        number = int(text)
    except ValueError:
        return None
    else:
        return number
    finally:
        print("done")
