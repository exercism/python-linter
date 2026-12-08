import re

def has_letters(msg):
    return bool(re.match(r".*[a-zA-Z]+.*", msg))

def is_capital_letters(msg):
    letters = [l for l in msg]
    return has_letters(msg) and all(map(lambda l: l.upper() == l, letters))

def is_question(msg):
    return msg[-1] == '?'

def is_silence(msg):
    return msg.strip() == ''

def response(hey_bob):
    msg = hey_bob.strip()
    
    if is_silence(msg):
        return "Fine. Be that way!"
    elif is_question(msg) and is_capital_letters(msg):
        return "Calm down, I know what I'm doing!"
    elif is_question(msg):
        return "Sure."
    elif is_capital_letters(msg):
        return "Whoa, chill out!"
    else:
        print(is_capital_letters(msg))
        return "Whatever."