# checks: unnecessary-lambda
"""Lambdas that only call a function with their own arguments."""


def apply(values, function):
    """Run a function over values."""
    return [function(value) for value in values]


apply([1], lambda value: str(value))  # [unnecessary-lambda]
apply([1], lambda: print())  # [unnecessary-lambda]
apply([1], lambda *args: print(*args))  # [unnecessary-lambda]
apply([1], lambda value: str(value, "utf-8"))
apply([1], lambda value, base=10: int(value, base))
apply([1], lambda value: value.strip().lower(value))
apply([1], lambda value: value(value))
apply([1], lambda **kwargs: dict(**kwargs))  # [unnecessary-lambda]
apply([1], lambda **kwargs: dict(size=1, **kwargs))


def later(values):
    """A name that is assigned again after the lambda may change."""
    convert = lambda value: handler(value)
    handler = str
    return apply(values, convert)
