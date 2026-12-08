# checks: consider-iterating-dictionary, consider-using-dict-items
"""Loops over a dict's keys."""
from collections import Counter

PRICES = {"apple": 1, "pear": 2}


def report(word):
    """Report on the prices."""
    for fruit in PRICES.keys():  # [consider-iterating-dictionary]
        print(fruit)
    if word in PRICES.keys():  # [consider-iterating-dictionary]
        print(word)
    for fruit in PRICES:  # [consider-using-dict-items]
        print(fruit, PRICES[fruit])
    for fruit in PRICES:
        PRICES[fruit] += 1
    return [PRICES[fruit] for fruit in PRICES]  # [consider-using-dict-items]


def counted(text, table):
    """Counters and parameters."""
    letters = Counter(text)
    for letter in letters.keys():  # [consider-using-dict-items]
        print(letters[letter])
    for key in table.keys():
        print(table[key])
    built = dict(table)
    if "a" in built.keys():
        return built
    return letters.keys() - PRICES.keys()


class Shop:
    """A shop."""

    def __init__(self):
        self.stock = {}

    def show(self):
        """Show the stock."""
        for item in self.stock:  # [consider-using-dict-items]
            print(self.stock[item])
        return sorted(self.stock.keys())


def build_counts(items):
    """Build a dict from a list of pairs, which astroid rebuilds as a dict literal."""
    pairs = []
    for item in set(items):
        pairs += [(item, items.count(item))]
    return dict(pairs)


def rebuilt_dicts(items, limit):
    """Loop over dicts made by dict(), dict.fromkeys() and a function that returns one."""
    brackets = dict([("[", "]"), ("(", ")")])
    if "[" in brackets.keys():  # [consider-iterating-dictionary]
        print(brackets)
    marks = dict.fromkeys(range(2, limit), True)
    for number in marks:  # [consider-using-dict-items]
        print(marks[number])
    counts = build_counts(items)
    for item in counts:  # [consider-using-dict-items]
        print(counts[item])
    zipped = dict(zip(items, items))
    for item in zipped:
        print(zipped[item])
