# checks: unreachable
"""Code after return, raise, break, continue and exit calls."""
import sys
from sys import exit as leave
from typing import NoReturn


def stop(message) -> NoReturn:
    """Never returns."""
    raise SystemExit(message)


def after_return(number):
    """Only the first statement after the jump is reported."""
    return number
    print(number)  # [unreachable]
    print(number)


def in_loop(numbers):
    """Each jump in a loop."""
    for number in numbers:
        if number:
            continue
            print(number)  # [unreachable]
        break
        print(number)  # [unreachable]


def exits(code):
    """Calls that end the program."""
    if code == 1:
        sys.exit(code)
        print(code)  # [unreachable]
    elif code == 2:
        leave(code)
        print(code)  # [unreachable]
    elif code == 3:
        stop(code)
        print(code)  # [unreachable]
    raise ValueError(code)


def generator():
    """A yield after raise marks a generator, so it is allowed."""
    raise ValueError("failure")
    yield


def last_statement(number):
    """Nothing follows these jumps."""
    if number:
        return number
    callback = lambda: sys.exit(1)
    callback()
    return number
