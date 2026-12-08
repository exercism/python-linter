# checks: eq-without-hash
"""Classes that define __eq__."""


class Point:  # [eq-without-hash]
    """A point."""

    def __init__(self, x_pos, y_pos):
        self.x_pos = x_pos
        self.y_pos = y_pos

    def __eq__(self, other):
        return (self.x_pos, self.y_pos) == (other.x_pos, other.y_pos)


class HashedPoint(Point):
    """A point that can go in a set."""

    def __eq__(self, other):
        return super().__eq__(other)

    def __hash__(self):
        return hash((self.x_pos, self.y_pos))


class Unhashable(Point):
    """Setting __hash__ to None counts as defining it."""
    __hash__ = None

    def __eq__(self, other):
        return False


class Inherits(Point):
    """No __eq__ of its own."""

    def area(self):
        """No area."""
        return self.x_pos * 0


class Assigned:  # [eq-without-hash]
    """An __eq__ assigned in the body."""
    __eq__ = object.__eq__
