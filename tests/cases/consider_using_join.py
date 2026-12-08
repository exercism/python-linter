# checks: consider-using-join
"""Strings built up with += in a loop."""


def shout(words):
    """Join words."""
    result = ""
    for word in words:
        result += word  # [consider-using-join]
    spaced = ""
    for word in words:
        spaced += f"{word} "  # [consider-using-join]
    return result, spaced


def not_joins(words, start):
    """Loops that do more than concatenate."""
    result = ""
    for word in words:
        result += word.upper()
    total = 0
    for word in words:
        total += word
    text = start
    for word in words:
        text += word
    other = ""
    for word in words:
        other += word
        print(other)
    both = ""
    for word in words:
        both += f"{word}{word}"
    return result, total, text, other, both
