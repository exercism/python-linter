# checks: consider-using-enumerate, use-sequence-for-iteration
"""Loops over range(len(...)) and over set literals."""


class Board:
    """A board of cells."""

    def __init__(self, cells):
        self.cells = cells

    def show(self):
        """Show the cells."""
        for index in range(len(self.cells)):  # [consider-using-enumerate]
            print(self.cells[index])


def pairs(numbers, other):
    """Loop by index."""
    for index in range(len(numbers)):  # [consider-using-enumerate]
        print(index, numbers[index])
    for index in range(0, len(numbers)):  # [consider-using-enumerate]
        print(numbers[index])
    for index in range(1, len(numbers)):
        print(numbers[index] - numbers[index - 1])
    for index in range(len(numbers)):
        print(other[index])
    for index in range(len(numbers)):
        print(index)
    for index in range(len(numbers)):
        print([numbers[index] for _ in other])


def colours():
    """Loop over set literals."""
    for colour in {"red", "green"}:  # [use-sequence-for-iteration]
        print(colour)
    for colour in ["red", "green"]:
        print(colour)
    return [colour for colour in {"red", "blue"}]  # [use-sequence-for-iteration]


def unpacked(extra):
    """A starred set isn't written out in place."""
    for colour in {*extra, "red"}:
        print(colour)
