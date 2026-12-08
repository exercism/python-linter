# checks: bad-builtin
"""Calls to map and filter."""


def squares(numbers):
    """Square the numbers."""
    return list(map(lambda n: n * n, numbers))  # [bad-builtin]


def evens(numbers):
    """Keep the even numbers."""
    return [n for n in filter(lambda n: n % 2 == 0, numbers)]  # [bad-builtin]


def mapped(numbers, map):
    """A parameter called map isn't the builtin."""
    return map(numbers)


def nested(numbers):
    """A local function called filter isn't the builtin."""
    def filter(values):
        return values
    return filter(numbers), sorted(numbers)


def outer():
    """A name in an enclosing function doesn't count."""
    map = dict

    def inner(numbers):
        return map(str, numbers)  # [bad-builtin]
    return inner
