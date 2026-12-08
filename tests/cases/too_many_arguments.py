# checks: too-many-arguments, too-many-positional-arguments, keyword-arg-before-vararg
"""Functions with many parameters, and defaults before *args."""


def six(first, second, third, fourth, fifth, sixth):  # [too-many-arguments, too-many-positional-arguments]
    """Six positional parameters."""
    return first, second, third, fourth, fifth, sixth


def keywords(first, second, third, *, fourth, fifth, sixth):  # [too-many-arguments]
    """Six parameters, three positional."""
    return first, second, third, fourth, fifth, sixth


def ignored(first, second, third, fourth, fifth, _sixth):
    """A parameter starting with an underscore doesn't count."""
    return first, second, third, fourth, fifth


class Account:
    """Methods don't count self or cls."""

    def update(self, first, second, third, fourth, fifth):
        """Five after self."""
        return self, first, second, third, fourth, fifth

    @classmethod
    def create(cls, first, second, third, fourth, fifth):
        """Five after cls."""
        return cls, first, second, third, fourth, fifth

    @staticmethod
    def check(first, second, third, fourth, fifth, sixth):  # [too-many-arguments, too-many-positional-arguments]
        """A static method counts every parameter."""
        return first, second, third, fourth, fifth, sixth


def total(start=0, *numbers):  # [keyword-arg-before-vararg]
    """A default before *args."""
    return start + sum(numbers)


def total_after(*numbers, start=0):
    """A keyword-only default after *args."""
    return start + sum(numbers)


def positional_only(start=0, /, *numbers):
    """Only positional-only parameters before *args."""
    return start + sum(numbers)
