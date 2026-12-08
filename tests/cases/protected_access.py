# checks: protected-access
"""Access to protected members."""


class Account:
    """A class with a protected member."""

    _registry = {}

    def __init__(self, balance):
        self._balance = balance

    def merge(self, other):
        """Another instance of the same class is still a client."""
        return self._balance + other._balance  # [protected-access]

    def __add__(self, other):
        return self._balance + other._balance

    def registry(self):
        """The class's own name is fine."""
        return Account._registry, type(self)._registry, self.__class__._registry

    @classmethod
    def copy(cls, balance):
        """An instance made from cls is fine."""
        account = cls(balance)
        account._balance = balance
        return account._balance

    @staticmethod
    def peek(account):
        """A static method has no self."""
        return account._balance  # [protected-access]


class Savings(Account):
    """A subclass may use its base's name."""

    def interest(self):
        """Through the base class or super()."""
        return Account._registry, super()._registry


def report(account):
    """Outside any class."""
    account._balance = 0  # [protected-access]
    account._balance += 1
    return account._balance  # [protected-access]


def unwrap(value: Account._registry):
    """Annotations are fine."""
    return value
