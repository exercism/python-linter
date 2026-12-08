# checks: no-self-use
"""Methods that never use self."""
import abc
from functools import cached_property


class Garden:
    """A garden."""

    def __init__(self, plants):
        self.plants = plants

    def __str__(self):
        return "garden"

    def describe(self, name):  # [no-self-use]
        """Doesn't use self."""
        return f"{name} grows here"

    async def water(self):  # [no-self-use]
        """Async methods count too."""
        return 1

    def count(self):
        """Uses self."""
        return len(self.plants)

    def inner(self):
        """A nested function that uses self counts."""
        return lambda: self.plants

    def nested_class(self):  # [no-self-use]
        """A method of a nested class has its own self."""
        class Helper:
            """Help."""
            def help(self):
                """Uses its own self."""
                return self
        return Helper

    @staticmethod
    def static(name):
        """Static methods are skipped."""
        return name

    @classmethod
    def build(cls):
        """Class methods are skipped."""
        return 1

    @property
    def size(self):
        """Properties are skipped."""
        return 1

    @cached_property
    def area(self):
        """Cached properties are skipped."""
        return 2

    def todo(self):
        """Abstract-looking bodies are skipped."""
        raise NotImplementedError

    def empty(self):
        """Only a docstring."""

    @abc.abstractmethod
    def plan(self):
        """Abstract."""
        return 3


class Tomato(Garden):
    """Overrides are skipped."""

    def describe(self, name):
        return name

    def get(self, key):  # [no-self-use]
        """Not on any base."""
        return key


class Notes(dict):
    """Overrides of builtin methods are skipped."""

    def get(self, key, default=None):
        return default
