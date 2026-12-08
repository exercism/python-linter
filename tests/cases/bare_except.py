# checks: bare-except, try-except-raise, raise-missing-from
"""Exception handlers."""


class ParseError(ValueError):
    """A parsing error."""


def parse(text):
    """Turn text into a number in several ways."""
    try:
        number = int(text)
    except:  # [bare-except]
        number = 0
    try:
        number = int(text)
    except:  # [try-except-raise]
        raise
    try:
        number = int(text)
    except ValueError:  # [try-except-raise]
        raise
    except TypeError:
        number = 0
    try:
        number = int(text)
    except ParseError:
        raise
    except ValueError:
        number = -1
    return number


def convert(text):
    """Raise new errors from caught ones."""
    try:
        return float(text)
    except ValueError as error:
        if not text:
            raise ParseError("empty") from error
        if text.isspace():
            raise error
        raise ParseError("bad number")  # [raise-missing-from]
    except TypeError:
        raise ParseError("not text")  # [raise-missing-from]
