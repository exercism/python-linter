# checks: bad-str-strip-call
"""str.strip calls with a repeated character in their argument."""


def tidy(sentence):
    """The receiver is a str because str methods give a str."""
    sentence = "".join(sorted(sentence))
    sentence = sentence.replace('""', "")
    sentence = sentence.strip("  ,")  # [bad-str-strip-call]
    return sentence.strip(" ,")
