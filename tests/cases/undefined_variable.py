# checks: undefined-variable
"""Names that are never bound, and near-misses that are fine."""
import math


def area(radius):
    return math.pi * radius ** 2 * scale  # [undefined-variable]


def total(numbers):
    result = 0
    for number in numbers:
        result += number
    return result + bonus  # [undefined-variable]


def describe(animal):
    try:
        return animal.name + missing_suffix
    except NameError:
        return unknown_name  # [undefined-variable]


class Robot:
    def __init__(self, name):
        self.name = name

    def rename(self):
        self.name = new_name  # [undefined-variable]

    def label(self):
        return f"{self.name}-{Robot.__name__}-{__class__}"


def counts(words):
    return {word: len(word) for word in words if word not in skipped}  # [undefined-variable]


print(area(2), total([1, 2]), describe(None), len(counts(["a"])))
del undefined_global  # [undefined-variable]
