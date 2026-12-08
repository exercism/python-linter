# checks: stop-iteration-return, use-yield-from
"""Generators that end with StopIteration, and loops that only yield."""
import itertools


class Exhausted(StopIteration):
    """Raised when nothing is left."""


def first_items(iterables):
    for iterable in iterables:
        yield next(iter(iterable))  # [stop-iteration-return]


def safe_first_items(iterables):
    for iterable in iterables:
        yield next(iter(iterable), None)
        try:
            yield next(iter(iterable))
        except StopIteration:
            return


def counting():
    counter = itertools.count()
    yield next(counter)


def stopping(numbers):
    for number in numbers:  # [use-yield-from]
        yield number
    if not numbers:
        raise StopIteration  # [stop-iteration-return]
    raise Exhausted()  # [stop-iteration-return]


def not_a_generator(numbers):
    return next(iter(numbers))


def yields_doubles(numbers):
    for number in numbers:
        yield number * 2
