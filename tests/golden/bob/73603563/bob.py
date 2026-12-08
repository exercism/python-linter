def response(hey_bob) -> str:
    if type(hey_bob) is not str:
        raise TypeError("need to pass a string to response")
    hey_bob = hey_bob.strip()
    if not hey_bob:
        return "Fine. Be that way!"
    is_question = hey_bob[len(hey_bob)-1] == '?'
    is_upper = hey_bob.isupper()

    if is_upper and is_question:
        return "Calm down, I know what I'm doing!"
    if is_upper:
        return "Whoa, chill out!"
    if is_question:
        return "Sure."
   
    return "Whatever."
