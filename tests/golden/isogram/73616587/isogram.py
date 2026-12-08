import re

def is_letter(value):
    return re.match(r"[a-zA-Z]", value)

def is_isogram(phrase):
    letters = list(phrase)
    letters = list(
        filter(
            is_letter,
            map(
                lambda l: l.lower(),
                letters
            )
        )
    )
    s = set(letters)
    return len(s) == len(letters)
