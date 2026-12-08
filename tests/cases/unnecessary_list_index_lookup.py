# checks: unnecessary-list-index-lookup, unnecessary-dict-index-lookup
"""Index lookups that repeat the loop's own variables."""


def show(names, ages):
    """Print names and ages."""
    for index, name in enumerate(names):
        print(name, names[index])  # [unnecessary-list-index-lookup]
    for index, name in enumerate(names, start=1):
        print(name, names[index])
    for index, name in enumerate(names):
        names[index] = name.title()
    for index, name in enumerate(names):
        if name:
            print(names[index])
    for index, name in enumerate(names):
        print(ages[index], name)
    return [names[index] for index, name in enumerate(names)]  # [unnecessary-list-index-lookup]


def nested(rows):
    """With a nested loop the lookups are reported once the loop is checked."""
    for row_index, row in enumerate(rows):
        for cell in row:
            print(cell, rows[row_index])  # [unnecessary-list-index-lookup]


def scores():
    """Look up values while looping over items()."""
    table = {"ann": 3, "bob": 4}
    for name, score in table.items():
        print(name, score, table[name])  # [unnecessary-dict-index-lookup]
    for pair in table.items():
        print(table[pair[0]])  # [unnecessary-dict-index-lookup]
    for name, score in table.items():
        table[name] = score + 1
    totals = {name: table[name] for name, score in table.items()}  # [unnecessary-dict-index-lookup]
    return totals


def unknown(table):
    """A parameter could be anything, so its items() isn't followed."""
    for name, score in table.items():
        print(table[name], score)
