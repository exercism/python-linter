# checks: inconsistent-quotes, redundant-u-string-prefix, anomalous-backslash-in-string, implicit-str-concat, bad-str-strip-call, invalid-character-sub
"""String literals."""

PUNCTUATION = "..!"
COLOURS = ["red", "green"  # [implicit-str-concat]
           "blue"]
PAIRS = ("ab" "cd", "ef")  # [implicit-str-concat]
MESSAGE = ("a long message "
           "split over lines")
PATTERN = r"\d+" "\s"  # [anomalous-backslash-in-string]


def clean(word):
    """Clean a word."""
    word = word.strip("..")
    word = PUNCTUATION.strip("!!")  # [bad-str-strip-call]
    word = "ab".lstrip("aa") + str(word).rstrip(PUNCTUATION)  # [bad-str-strip-call, bad-str-strip-call]
    if word == 'stop':  # [inconsistent-quotes]
        return "it's"
    return u"done" + 'x"y'  # [redundant-u-string-prefix]


def escapes(text):
    """Escapes."""
    first = "\d" + "\n"  # [anomalous-backslash-in-string]
    second = b"\w" + r"\w" + "\\w"  # [anomalous-backslash-in-string]
    print(f"\d{text}", "\N{BULLET}")
    return first, second


SUB = "ab"  # [invalid-character-sub]
