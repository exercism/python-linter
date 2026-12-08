# checks: no-self-argument, no-method-argument
"""Methods without self."""


class Garden:
    """A class with odd methods."""

    def plant(seed):  # [no-self-argument]
        """The first parameter isn't called self."""
        return seed

    def water():  # [no-method-argument]
        """No parameters at all."""
        return 1

    def prune(*branches):  # [no-self-argument]
        """Only *args."""
        return branches

    def harvest(*, crop):  # [no-method-argument]
        """Only keyword-only parameters."""
        return crop

    @staticmethod
    def soil(kind):
        """A static method needs no self."""
        return kind

    @classmethod
    def create(klass):
        """A class method is checked elsewhere."""
        return klass

    def __new__(cls):
        return super().__new__(cls)


class Meta(type):
    """A metaclass's methods take cls."""

    def register(cls):
        """Fine for a metaclass."""
        return cls


def plain(value):
    """A function, not a method."""
    return value
