# checks: singleton-comparison, literal-comparison, comparison-with-itself, misplaced-comparison-constant
"""Comparisons with singletons, literals, constants and themselves."""


def describe(value, items):
    """Describe a value."""
    if value == None:  # [singleton-comparison]
        return "missing"
    if value is None:
        return "missing"
    if items != False:  # [singleton-comparison]
        print("some items")
    flag = value == True  # [singleton-comparison]
    if value is "text":  # [literal-comparison]
        return "text"
    if value is not []:  # [literal-comparison]
        print("not a fresh list")
    if value is True:
        return "true"
    if value == value:  # [comparison-with-itself]
        print("always")
    if items.count == items.count:  # [comparison-with-itself]
        print("always")
    if 5 < value:  # [misplaced-comparison-constant]
        return "big"
    if 0 < value < 5:
        return "small"
    if 1 == 1:  # [comparison-with-itself]
        return "never"
    return flag
