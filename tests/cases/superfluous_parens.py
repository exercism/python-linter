# checks: superfluous-parens, unnecessary-semicolon, multiple-statements, trailing-comma-tuple
"""Parentheses, semicolons, statements per line and trailing commas."""


def score(word, letters):
    """Score a word."""
    total = 0
    for letter in (word):
        if (letter in letters):  # [superfluous-parens]
            total += 1;  # [unnecessary-semicolon]
    if not (total > 3 and word):
        return 0
    if (total, word) == (0, ""):
        return -1
    while (total > 10):  # [superfluous-parens]
        total -= 1
    if total: total += 1
    return (total)  # [superfluous-parens]


def pairs(items):
    """Pairs of items."""
    result = items[0],  # [trailing-comma-tuple]
    first = (items[0],)
    rest = [
        items[1],
    ]
    if items: print(items)  # [multiple-statements]
    else: print("none")
    for item in items: print(item)  # [multiple-statements]
    print(result); print(first)  # [multiple-statements]
    return rest,  # [trailing-comma-tuple]


class Empty: pass  # [multiple-statements]


class Stub:
    """A stub."""

    def run(self): ...


def guarded(value):
    """Guard a value."""
    try: value = int(value)  # [multiple-statements]
    except ValueError: return None  # [multiple-statements]
    finally: print(value)  # [multiple-statements]
    with open(value, encoding="utf-8") as handle: return handle  # [multiple-statements]
