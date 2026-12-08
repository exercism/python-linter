# checks: consider-refactoring-into-while-condition
"""`while True:` loops that start with a test and a break."""


def drain(queue):
    """Empty the queue."""
    while True:  # [consider-refactoring-into-while-condition]
        if not queue:
            break
        queue.pop()


def count_down(number):
    """Count down."""
    while 1:  # [consider-refactoring-into-while-condition]
        if number < 0:
            break
        elif number > 100:
            break
        number -= 1
    return number


def search(items, wanted):
    """The break isn't the first statement of the `if`."""
    while True:
        if items:
            print(items.pop())
            break
    while True:
        items.pop()
        if not items:
            break
    while items:
        if items[0] == wanted:
            break
        items.pop(0)


def tainted(items):
    """An `else` that isn't an `if` ends the search, after its own candidates."""
    while True:  # [consider-refactoring-into-while-condition]
        if not items:
            break
        else:
            items.pop()
        if len(items) > 3:
            break
