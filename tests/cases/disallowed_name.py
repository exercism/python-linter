# checks: disallowed-name, invalid-name
"""Names that are too short or that break the naming style."""
from enum import Enum

MAX_SIZE = 10
limit = 5  # [invalid-name]
words = ["apple", "banana"]
x = 3  # [disallowed-name]
for item in words:
    print(item)


class Color(Enum):
    """Colours."""

    red = 1  # [invalid-name]
    BLUE = 2


class gardenPlan:  # [invalid-name]
    """A plan."""

    def __init__(self, rows):
        self.rows = rows
        self.Width = 3  # [invalid-name]
        self.ab = 4  # [disallowed-name]

    def plantRows(self, xy):  # [invalid-name, disallowed-name]
        """Plant the rows."""
        for i in range(self.rows):  # [disallowed-name]
            print(i, xy, self.ab, self.Width)


def count_words(text, *ab):
    """Count the words."""
    try:
        total = len(text.split())
    except AttributeError as e:  # [disallowed-name]
        print(e)
        total = 0
    letters = [w for w in text]  # [disallowed-name]
    Result = total  # [invalid-name]
    Kind = Color
    text = "changed"
    return Result, letters, ab, Kind, text


if __name__ == "__main__":
    answer = count_words("one two")


def double(layers):
    """Pylint can't infer a call that passes a parameter on to another function."""
    return layers * 2


def total_time(layers, minutes):
    """Pylint infers this call's own arguments, but not the call to double inside it."""
    return double(layers) + minutes


def fixed_time(minutes):
    """Pylint infers a call with constant arguments inside a call."""
    return double(3) + minutes


doubled = double(3)  # [invalid-name]
elapsedTime = total_time(3, 10)
fixedTime = fixed_time(10)  # [invalid-name]
