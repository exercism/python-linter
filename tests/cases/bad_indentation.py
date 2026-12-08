# checks: bad-indentation
"""Indentation that isn't four spaces per level."""


def two_spaces(numbers):
  """Two spaces."""  # [bad-indentation]
  total = 0  # [bad-indentation]
  for number in numbers:  # [bad-indentation]
      total += number  # [bad-indentation]
  return total  # [bad-indentation]


def four_spaces(numbers):
    """Four spaces."""
    total = [
      number  # continuation lines don't count
        for number in numbers
    ]
    if total:
        return total
    return None


class Mixed:
    """Mostly four spaces."""

    def method(self):
        """A method."""
        if self:
             return 1  # [bad-indentation]
        return 0
