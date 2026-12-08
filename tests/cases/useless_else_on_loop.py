# checks: useless-else-on-loop
"""Loops with an else clause."""


def find(items, wanted):
    """The else clause runs only if the loop didn't break."""
    for item in items:
        if item == wanted:
            break
    else:
        return None
    return wanted


def no_break(items):
    """Without a break, the else clause always runs."""
    for item in items:
        print(item)
    else:  # [useless-else-on-loop]
        print("done")


def inner_break(rows):
    """A break in an inner loop doesn't end the outer loop."""
    for row in rows:
        for cell in row:
            if cell:
                break
    else:  # [useless-else-on-loop]
        print("done")


def while_loop(count):
    """The same applies to while loops."""
    while count:
        count -= 1
    else:  # [useless-else-on-loop]
        print("done")


def inner_else_break(rows):
    """A break in the inner loop's else clause ends the outer loop."""
    for row in rows:
        for cell in row:
            print(cell)
        else:
            break
    else:
        print("done")
