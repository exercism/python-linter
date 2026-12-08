# checks: return-in-init, return-outside-function, duplicate-argument-name
"""Returns in the wrong place, and repeated parameters."""


class Account:
    """Constructors."""

    def __init__(self, balance):  # [return-in-init]
        self.balance = balance
        if balance < 0:
            return
        return balance

    return None  # [return-outside-function]


class Plain:
    """A bare return or a return in a nested function is fine."""

    def __init__(self, value):
        def check():
            return value
        if check():
            return
        self.value = value


def __init__(value):
    """A function outside a class isn't a constructor."""
    return value


def add(first, second, first):  # [duplicate-argument-name]
    """Python itself refuses this when compiling."""
    return first + second


def combine(first, *first, **first):  # [duplicate-argument-name, duplicate-argument-name]
    """Each repeat is reported."""
    return first
