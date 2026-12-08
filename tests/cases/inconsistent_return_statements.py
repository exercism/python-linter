# checks: inconsistent-return-statements, useless-return
"""Functions that mix return values with bare or implicit returns."""
import sys


def find(items, wanted):  # [inconsistent-return-statements]
    for item in items:
        if item == wanted:
            return item


def find_or_none(items, wanted):
    for item in items:
        if item == wanted:
            return item
    return None


def sign(number):  # [inconsistent-return-statements]
    if number > 0:
        return 1
    if number < 0:
        return -1
    return


def describe(number):
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"


def checked(number):
    if number < 0:
        raise ValueError("negative")
    return number


def parse(text):
    try:
        return int(text)
    except ValueError:
        sys.exit(1)


def forever(queue):
    while True:
        if queue:
            return queue.pop()


def log(message):  # [useless-return]
    print(message)
    return None


def log_twice(message):  # [useless-return]
    """Print the message twice."""
    if message:
        print(message)
    else:
        print(message * 2)
        return


def stop():
    return
