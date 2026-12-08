# checks: consider-using-get
"""`if key in d: x = d[key]` blocks."""


def stops(**kwargs):
    """Astroid takes `**kwargs` as a dictionary."""
    if "stops" in kwargs:  # [consider-using-get]
        found = kwargs["stops"]
    else:
        found = kwargs
    return found


def others(*args):
    """`*args` is a tuple."""
    if "stops" in args:
        found = args["stops"]
    else:
        found = args
    return found
