def response(hey_bob):
    hey_bob = hey_bob.strip()
    resp = "Whatever."
    if hey_bob.isspace() or not len(hey_bob):
        resp = "Fine. Be that way!"
    elif hey_bob[-1] == '?' and hey_bob.isupper():
        resp = "Calm down, I know what I'm doing!"
    elif hey_bob[-1] == '?':
        resp = "Sure."
    elif hey_bob.isupper():
        resp = "Whoa, chill out!"

    return resp
