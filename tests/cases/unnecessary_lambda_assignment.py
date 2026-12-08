# checks: unnecessary-lambda-assignment
"""Lambdas assigned to names."""

square = lambda number: number * number  # [unnecessary-lambda-assignment]
double, halve = lambda n: n * 2, lambda n: n / 2  # [unnecessary-lambda-assignment, unnecessary-lambda-assignment]
first, second = (lambda n: n, 5, 6)  # [unnecessary-lambda-assignment]
handlers = {"double": lambda n: n * 2}
handlers["halve"] = lambda n: n / 2
scores: dict = {}
pick = sorted


def apply(numbers):
    """Lambdas passed straight to a function are fine."""
    if (keyed := lambda n: -n):  # [unnecessary-lambda-assignment]
        return sorted(numbers, key=keyed)
    return sorted(numbers, key=lambda n: n)


class Robot:
    """A lambda in a class body is still an assignment."""
    turn = lambda self: None  # [unnecessary-lambda-assignment]
