# checks: pointless-statement, pointless-string-statement, expression-not-assigned, pointless-exception-statement
"""Statements with no effect."""


class LookupFailed(KeyError):
    """A custom exception."""


class Holder:
    """An attribute docstring follows an assignment."""

    size = 1
    """The size."""

    class Problem(Exception):
        """Nested exception."""

    def __init__(self):
        self.count = 0
        """The count."""
        "Not after an assignment."  # [pointless-string-statement]

    def method(self):
        """Strings in other methods are always reported."""
        self.count = 1
        "No effect."  # [pointless-string-statement]
        self.Problem("oops")  # [pointless-exception-statement]


def statements(numbers, holder):
    """Expressions used as statements."""
    numbers[0]  # [pointless-statement]
    numbers == [1]  # [pointless-statement]
    f"{numbers}"  # [pointless-statement]
    numbers.append(1)
    [print(number) for number in numbers]  # [expression-not-assigned]
    numbers.sort() or numbers.reverse()  # [expression-not-assigned]
    ValueError("bad")  # [pointless-exception-statement]
    LookupFailed("missing")  # [pointless-exception-statement]
    holder.Problem("unknown")
    ...
    try:
        numbers[1]
    except IndexError:
        pass


"""A string after a function."""  # [pointless-string-statement]
VALUE = 1
"""The value."""
