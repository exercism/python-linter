# checks: chained-comparison, consider-using-in, simplifiable-condition, condition-evals-to-constant
"""Conditions made of several comparisons."""


def in_range(number, low, high):
    if number > low and number < high:  # [chained-comparison]
        return True
    if low <= number and number <= high and number != 5:  # [chained-comparison]
        return True
    if number > 0 and high > 10:
        return True
    return number >= 0 and number <= 100  # [chained-comparison]


def is_vowel(letter):
    if letter == "a" or letter == "e" or letter == "i":  # [consider-using-in]
        return True
    if letter != "y" and letter != "w":  # [consider-using-in]
        return False
    return letter == "o" or letter.upper() == "U"


def flags(enabled, verbose):
    if enabled and True:  # [simplifiable-condition]
        print(enabled)
    if verbose or False:  # [simplifiable-condition]
        print(verbose)
    while False and enabled:  # [condition-evals-to-constant]
        print(enabled)
    if enabled or verbose:
        print("either")
    return enabled and True
