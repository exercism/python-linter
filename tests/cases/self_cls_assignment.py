# checks: self-cls-assignment
"""Assigning to a method's self or cls argument."""


class Counter:
    """Methods that replace their first argument."""

    def reset(self, other):
        """Assigns self."""
        self = other  # [self-cls-assignment]
        self, other = other, self  # [self-cls-assignment]
        [self, other] = other, self
        return self

    @classmethod
    def build(cls):
        """Assigns cls."""
        cls = None  # [self-cls-assignment]
        return cls

    @staticmethod
    def helper(value):
        """A static method has no self."""
        value = 1
        return value

    def outer(self):
        """A nested function has its own arguments."""

        def inner(value):
            self = value
            return self

        def changes():
            nonlocal self
            self = None  # [self-cls-assignment]

        return inner, changes


def free(self):
    """A plain function."""
    self = 1
    return self
