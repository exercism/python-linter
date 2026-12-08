# checks: use-dict-literal, use-list-literal
"""Empty dicts and lists made by calling dict() and list()."""


class Inventory:
    """Stock levels."""

    def __init__(self):
        self.items = dict()  # [use-dict-literal]
        self.history = list()  # [use-list-literal]
        self.labels = dict(apple=1, pear=2)  # [use-dict-literal]
        self.defaults = dict(**self.labels)  # [use-dict-literal]

    def copy(self, other):
        """Copies are fine."""
        self.items = dict(other)
        self.history = list(other)
        return dict(self.items, extra=1), list(range(3))


def counts(words):
    """Count words."""
    result = dict()  # [use-dict-literal]
    seen = list()  # [use-list-literal]
    for word in words:
        result[word] = result.get(word, 0) + 1
        seen.append(word)
    return result, seen, dict([("a", 1)])


def shadowed():
    """A name that the file rebinds isn't the builtin."""
    list = tuple  # pylint: disable=redefined-builtin
    return list()
