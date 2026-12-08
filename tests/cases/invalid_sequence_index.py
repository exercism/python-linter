# checks: invalid-sequence-index, unsubscriptable-object
"""Indexes and subscripts that can't work."""
COLORS = ["black", "brown", "red"]
CODES = {"black": 0, "brown": 1}
LIMIT = 3


class Palette:
    """A palette without item access."""

    def __init__(self, colors):
        self.colors = colors

    def first(self):
        """The first color."""
        return self.colors[0]


class Shelf(list):
    """A list with a name."""


def lookup(name, index):
    """Index lists and dicts with good and bad keys."""
    good = COLORS[index] + COLORS[0] + COLORS[-1] + COLORS[1:]
    bad = COLORS[name] + COLORS["red"]  # [invalid-sequence-index]
    shelf = Shelf()
    shelf[None] = "empty"  # [invalid-sequence-index]
    return good, bad, CODES["black"], CODES[name], "abc"[1.5]  # [invalid-sequence-index]


def report(palette):
    """Subscript values that don't support it."""
    count = LIMIT[0]  # [unsubscriptable-object]
    first = Palette(COLORS)[0]  # [unsubscriptable-object]
    seen = {color for color in COLORS}
    return count, first, palette[0], seen, lookup[0]  # [unsubscriptable-object]


def generate():
    """Yield the colors."""
    yield from COLORS


def last():
    """Subscript a generator and a set."""
    return generate()[0], {1, 2}[0]  # [unsubscriptable-object, unsubscriptable-object]


def collect(names):
    """Subscript a list's method in place of calling it."""
    found = []
    for name in names:
        found.append[name]  # [unsubscriptable-object]
    return found.count, "abc".upper


def winner_of(card, penalties):
    """Index with a name that is None on every path that reaches it, or that a guard keeps from being None."""
    decks = [[], []]
    holder = None
    turn = 0
    if card in penalties:
        holder = turn
    else:
        winner = holder
        decks[winner].append(card)  # [invalid-sequence-index]
    loser = None
    if loser is not None:
        decks[loser].append(card)
    paid = None
    assert paid is not None
    return decks[paid]
