# checks: self-assigning-variable
"""Variables assigned to themselves."""

total = 0
total = total  # [self-assigning-variable]


def swap(first, second):
    """Tuples are compared position by position."""
    first, second = first, second  # [self-assigning-variable, self-assigning-variable]
    first, second = second, first
    first = second = first
    (first,) = first
    return first, second


class Config:
    """Class attributes copying module names are allowed."""

    total = total
