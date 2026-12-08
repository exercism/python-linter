# checks: useless-object-inheritance, useless-parent-delegation
"""Classes that inherit from object, and methods that only call their parent."""


class Animal(object):  # [useless-object-inheritance]
    """Inherits from object."""

    def __init__(self, name):
        self.name = name

    def speak(self, loud=False):
        """Makes a noise."""
        return self.name.upper() if loud else self.name

    def __str__(self):
        return self.name


class Dog(Animal):
    """Some overrides only call the parent."""

    def __init__(self, name):  # [useless-parent-delegation]
        super().__init__(name)

    def speak(self, loud=False):  # [useless-parent-delegation]
        """Same signature, same call."""
        return super(Dog, self).speak(loud)

    def __str__(self):
        return super().__str__() + "!"


class Puppy(Dog):
    """Overrides that change something."""

    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def speak(self, loud=True):
        """A different default value."""
        return super().speak(loud)


class Plain:
    """Delegating to object's __init__ is useless."""

    def __init__(self):  # [useless-parent-delegation]
        super().__init__()


class Problem(Exception):
    """Exception's __init__ can't be compared."""

    def __init__(self):
        super().__init__()
