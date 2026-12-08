# checks: unnecessary-dunder-call
"""Calls to dunder methods."""


class Clock:
    """A clock."""

    def __init__(self, minutes):
        self.minutes = minutes

    def __eq__(self, other):
        return self.minutes.__eq__(other.minutes)

    def __hash__(self):
        return hash(self.minutes)

    def later(self, other):
        """Compare two clocks."""
        return self.minutes.__gt__(other.minutes)  # [unnecessary-dunder-call]

    def describe(self):
        """Describe the clock."""
        return super().__str__() + self.__repr__()  # [unnecessary-dunder-call]


class Alarm(Clock):
    """An alarm."""

    def reset(self):
        """Reset."""
        Clock.__init__(self, 0)
        return str.__len__("abc") + type(self).__len__(self)


def total(numbers):
    """Add up."""
    result = 0
    for number in numbers:
        result = result.__add__(number)  # [unnecessary-dunder-call]
    keyed = sorted(numbers, key=lambda n: n.__abs__())  # [unnecessary-dunder-call]
    setter = lambda store, value: store.__setitem__(0, value)
    return keyed, setter


def countdown():
    """A generator."""
    yield 1


TICKS = countdown()
FIRST = TICKS.__next__()
