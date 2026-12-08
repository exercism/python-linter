# checks: use-maxsplit-arg
"""Splitting a whole string to keep only its first or last part."""

LINE = "name,age,city"


def first_field(text):
    """Return the first field."""
    head = LINE.split(",")[0]  # [use-maxsplit-arg]
    tail = LINE.split(",")[-1]  # [use-maxsplit-arg]
    middle = LINE.split(",")[1]
    unknown = text.split(",")[0]
    limited = LINE.split(",", 1)[0]
    spaces = LINE.split()[0]
    return head, tail, middle, unknown, limited, spaces


def cleaned(text):
    """String methods return strings."""
    word = "a b c"
    last = word.upper().split(" ")[-1]  # [use-maxsplit-arg]
    first = str(text).split(sep=" ")[0]  # [use-maxsplit-arg]
    joined = ",".join(text)
    return last, first, joined.rsplit(",")[0]  # [use-maxsplit-arg]


def moving_index():
    """An index that changes inside the loop is left alone."""
    position = 0
    for _ in range(3):
        print(LINE.split(",")[position])
        position += 1


def header_width():
    """Split a string taken from a list literal."""
    table = ["Team | MP"]
    return len(table[0].split("|")[0])  # [use-maxsplit-arg]
