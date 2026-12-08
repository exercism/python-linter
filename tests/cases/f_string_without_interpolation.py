# checks: f-string-without-interpolation, consider-using-f-string
"""Formatting strings."""

NAMES = ["Ann", "Bob"]
SCORES = {"Ann": 3, "Bob": 4}


def headline(name, count):
    """Build a headline."""
    title = f"Results"  # [f-string-without-interpolation]
    width = f"{name:{count}}"
    line = "{} scored {}".format(name, count)  # [consider-using-f-string]
    other = "%s scored %d" % (name, count)  # [consider-using-f-string]
    both = "%s" % "x"  # [consider-using-f-string, consider-using-f-string]
    return title, width, line, other, both


def near_misses(name):
    """These stay as they are."""
    joined = "{}, {}".format(*NAMES)
    mapped = "%(Ann)s and %(Bob)s" % SCORES
    braces = "{%s}" % name
    escaped = "{}".format("\n")
    method = "{}".format
    modulo = 10 % 3
    return joined, mapped, braces, escaped, method, modulo, f"{name}"
