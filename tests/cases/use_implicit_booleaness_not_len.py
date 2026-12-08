# checks: use-implicit-booleaness-not-len, use-implicit-booleaness-not-comparison
"""Tests of a sequence's length or comparisons with an empty literal."""


def check(items, *extras):
    """Check whether things are empty."""
    names = ["ann"]
    if not len(items):  # [use-implicit-booleaness-not-len]
        return "empty"
    if len(names):  # [use-implicit-booleaness-not-len]
        return "names"
    if len(extras) and items:  # [use-implicit-booleaness-not-len]
        return "extras"
    if len(items):
        return "unknown"
    if len(names) > 1:
        return "several"
    while len([name for name in names if name]):  # [use-implicit-booleaness-not-len]
        names.pop()
    return bool(len("abc"))  # [use-implicit-booleaness-not-len]


def compare(items):
    """Compare with empty literals."""
    names = []
    word = "abc"
    count = 3
    if names == []:  # [use-implicit-booleaness-not-comparison]
        return 1
    if () != tuple(items):  # [use-implicit-booleaness-not-comparison]
        return 2
    if word == []:  # [use-implicit-booleaness-not-comparison]
        return 3
    if items == [] or count == {}:
        return 4
    return names == [] == items


class Shelf:
    """A shelf that is never false."""

    def __bool__(self):
        return True


def shelves():
    """A class with __bool__ is left alone."""
    return Shelf() == []


def sound(number, divisors):
    """Test the length of a string built up with +=."""
    result = ""
    for divisor in divisors:
        if number % divisor == 0:
            result += str(divisor)
    return result if len(result) else str(number)  # [use-implicit-booleaness-not-len]


def balanced(text):
    """Compare with [] a list that astroid can't infer after two slices of itself."""
    stack = []
    for char in text:
        stack.append(char)
        if char == ")":
            stack = stack[:len(stack) - 1]
        if char == "]":
            stack = stack[:len(stack) - 1]
    return stack == []
