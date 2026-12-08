import re
from re import *

def response(hey_bob):
    """
    Respons to input by specified response.
    Parameters:
        hey_bob (str):

    Returns:
        str: ...

    Examples:
        >>> response("How are you?")
        'Sure.'
        >>> response("ALL CAPITAL LETTERS")
        'Whoa, chill out!'
        >>> response("How are you!")
        "Calm down, I know what I'm doing!"
        >>> response("   ")
        'Fine. Be that way!'
        >>> response("All the way")
        'Whatever.'
    """
    if hey_bob.isupper():
        if hey_bob.strip().endswith("?"):
            return "Calm down, I know what I'm doing!"
        return "Whoa, chill out!"
    elif hey_bob.strip().endswith("?"):
        return "Sure."
    elif len(hey_bob) == 0 or hey_bob.isspace():
        return "Fine. Be that way!"
    else:
       return "Whatever."
