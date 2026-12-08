# checks: too-few-public-methods, too-many-instance-attributes
"""Classes with few public methods, and classes with many attributes."""
from abc import ABC
from dataclasses import dataclass
from enum import Enum
from typing import NamedTuple


class Point:  # [too-few-public-methods]
    """One public method."""

    def __init__(self, x_value, y_value):
        self.x_value = x_value
        self.y_value = y_value

    def distance(self):
        """Distance from the origin."""
        return (self.x_value ** 2 + self.y_value ** 2) ** 0.5


class Labelled(Point):
    """Inherits one public method and adds one."""

    def label(self):
        """A label."""
        return f"{self.x_value},{self.y_value}"


class Printable:  # [too-few-public-methods]
    """A special method counts as one."""

    def __str__(self):
        return "printable"


class Shape(ABC):  # [too-few-public-methods]
    """ABC brings no public methods."""


class Later(Unknown):  # [too-few-public-methods]
    """A base that can't be resolved brings nothing."""


class Colour(Enum):
    """Enums are exempt."""
    RED = 1


class Pair(NamedTuple):
    """Named tuples are exempt."""
    left: int
    right: int


@dataclass
class Record:
    """Dataclasses are exempt."""
    name: str


class BankError(Exception):
    """Exceptions are exempt."""


class Registry(dict):
    """A dict brings many public methods."""


class Robot:  # [too-few-public-methods, too-many-instance-attributes]
    """Eight attributes."""

    def __init__(self):
        self.name = self.model = self.colour = self.speed = None
        self.power = self.armour = self.weapon = self.owner = None
