# checks: non-ascii-name
"""Names with characters outside ASCII."""


def grüße(name):  # [non-ascii-name]
    """Greet someone."""
    café = name  # [non-ascii-name]
    if name:
        naïve = 1
        return naïve
    return café


class Größe:  # [non-ascii-name]
    """A size."""

    def __init__(self, wert):
        self.länge = wert  # [non-ascii-name]
        self.width = wert


größe = Größe(größe=1) if False else None  # [non-ascii-name, non-ascii-name]
