"""function finding Bob's answer to any question"""

import re

def response(hey_bob):
    
    trimmed = hey_bob.strip()
    is_question = re.search('\?$', trimmed)
    only_upper = re.search('[A-Z]', trimmed) and not(re.search('[a-z]', trimmed))
    is_silence = not(re.search('\S', trimmed))
    
    if not hey_bob:
            return "Fine. Be that way!"
    if hey_bob:
        if is_question and only_upper:
            return "Calm down, I know what I'm doing!"
        if is_question:
            return "Sure."
        if only_upper:
            return "Whoa, chill out!"
        if is_silence:
            return "Fine. Be that way!"
    return "Whatever."
