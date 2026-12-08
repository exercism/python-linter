# checks: attribute-defined-outside-init, method-hidden
"""Attributes set outside __init__, and attributes that hide methods."""


class Counter:
    """Counts things."""

    limit = 10

    def __init__(self):
        self.count = 0
        self.reset()

    def reset(self):
        """Called from __init__, so its attributes count as initialised."""
        self.history = []

    def increment(self):
        """Sets attributes outside __init__."""
        self.count += 1
        self.last = self.count  # [attribute-defined-outside-init]
        self.limit = 20
        setattr(self, "step", 1)  # [attribute-defined-outside-init]


class Timer(Counter):
    """Attributes set in the parent's __init__ are fine."""

    def start(self):
        """Sets a parent attribute and a new one."""
        self.count = 1
        self.started = True  # [attribute-defined-outside-init]


class LoggingMixin:
    """Mixins are skipped."""

    def log(self, message):
        """Remembers the message."""
        self.message = message


class Lamp:
    """A method hidden by an attribute of the same name."""

    def __init__(self):
        self.switch = False

    def switch(self):  # [method-hidden]
        """Never reachable on an instance."""
        return not self.switch

    @property
    def colour(self):
        """A property is fine."""
        return "white"

    @colour.setter
    def colour(self, value):
        self._colour = value


class Bulb(Lamp):
    """The parent defines the method too, so it is the parent's problem."""

    def switch(self):
        """Not reported."""
        return True
