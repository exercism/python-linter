# checks: consider-using-any-or-all
"""`for` loops that could be any() or all()."""


def has_even(numbers):
    """Any even number."""
    for number in numbers:  # [consider-using-any-or-all]
        if number % 2 == 0:
            return True
    return False


def all_positive(numbers):
    """All positive."""
    for number in numbers:  # [consider-using-any-or-all]
        if not number > 0:
            return False
    return True


def has_long_line(lines, limit):
    """A flag set in the loop and returned."""
    found = False
    for line in lines:  # [consider-using-any-or-all]
        if len(line) > limit:
            found = True
    return found


def first_even(numbers):
    """Returns a value, not a bool."""
    for number in numbers:
        if number % 2 == 0:
            return number
    return None


def with_elif(numbers):
    """An elif makes the logic too complex."""
    for number in numbers:
        if number > 10:
            return True
        elif number < 0:
            return False
    return False


def counts(numbers):
    """More than one statement in the loop."""
    for number in numbers:
        print(number)
        if number:
            return True
    return False
