"""Module to determine whether brackets are balanced in strings"""

BRACKET_PAIRS = {
    "[": "]",
    "{": "}",
    "(": ")",
}


def is_paired(input_string: str) -> bool:
    """return whether brackets in the input are balanced."""
    remaining_string = list(input_string)
    open_brackets = []
    for item in remaining_string:
        if item in BRACKET_PAIRS:
            open_brackets.append(item)
        elif item in BRACKET_PAIRS.values():
            if not len(open_brackets):
                return False
            if BRACKET_PAIRS[open_brackets[-1]] == item:
                open_brackets.pop(-1)
                continue
            return False
    return open_brackets == []
