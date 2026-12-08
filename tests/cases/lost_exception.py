# checks: lost-exception, return-in-finally, continue-in-finally
"""Jumps out of finally clauses."""


def read(path):
    """A return in finally hides the exception."""
    try:
        return open(path, encoding="utf-8").read()
    finally:
        return ""  # [lost-exception, return-in-finally]


def nested(path):
    """A return nested in an if inside finally."""
    try:
        handle = open(path, encoding="utf-8")
    finally:
        if path:
            return None  # [lost-exception, return-in-finally]
    return handle


def loops(items):
    """break and continue in finally."""
    for item in items:
        try:
            print(item)
        finally:
            if item:
                break  # [lost-exception]
            continue  # [continue-in-finally]


def inner_function(path):
    """A function defined in finally has its own returns."""
    try:
        print(path)
    finally:
        def helper():
            return path  # [return-in-finally]
        print(helper)


def loop_in_finally(items):
    """A loop inside finally owns its break."""
    try:
        print(items)
    finally:
        for item in items:
            if item:
                break
            continue
