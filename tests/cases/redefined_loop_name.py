# checks: redefined-loop-name
"""Loop variables assigned again inside the loop."""


def total(rows):
    """Add up the rows."""
    result = 0
    for row in rows:
        row = row.strip()  # [redefined-loop-name]
        for index, cell in enumerate(row):
            index += 1  # [redefined-loop-name]
            result += int(cell) * index
        for row in rows:  # [redefined-loop-name]
            result += len(row)
    else:
        row = None
    return result, row


def ignored(rows):
    """Dummy names, other scopes, annotations and walrus don't count."""
    for _ in rows:
        _ = 1
    for row in rows:
        row: str = row.upper()
        if (row := row.lower()):
            pass
        helper = lambda row: row
        squares = [row * 2 for row in rows]
        print(helper, squares)


def nested_function(rows):
    """A function in the loop has its own names."""
    for row in rows:
        def show():
            row = 1
            return row
        show()
