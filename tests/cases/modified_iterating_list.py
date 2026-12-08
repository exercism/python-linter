# checks: modified-iterating-list, modified-iterating-dict
"""Changing a list or dict inside a loop over it."""


def grow():
    """Appending to the list being looped over."""
    numbers = [1, 2, 3]
    for number in numbers:
        if number < 3:
            numbers.append(number * 10)  # [modified-iterating-list]
    for number in numbers[:]:
        numbers.remove(number)
    for number in [1, 2]:
        del number  # [modified-iterating-list]
    return numbers


def rename(other):
    """Adding keys to the dict being looped over."""
    scores = {"a": 1, "b": 2}
    for key in scores:
        scores[key] = 0
        scores[key + "!"] = 1  # [modified-iterating-dict]
        other[key] = 1
    for key in list(scores):
        scores[key * 2] = 2
    return scores


def unknown(items):
    """A parameter could be anything."""
    for item in items:
        items.append(item)


class Basket:
    """A basket."""

    def __init__(self):
        self.fruit = ["apple"]

    def clear(self):
        """Delete while looping."""
        for fruit in self.fruit:
            del fruit  # [modified-iterating-list]
