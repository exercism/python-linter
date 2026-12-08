def response(hey_bob):
    def is_question(hey_bob_stripped):
        if hey_bob_stripped.endswith("?"):
            return True
        return False
    def is_yelling(hey_bob_stripped):
        if hey_bob.isupper():
            return True
        return False
    def is_yelling_question(hey_bob_stripped):
        if is_question(hey_bob) and is_yelling(hey_bob):
            return True
        return False
    def is_silence(hey_bob_stripped):
        if not hey_bob_stripped:
            return True
        return False

    hey_bob_stripped = hey_bob.strip()
    if is_yelling_question(hey_bob_stripped):
        return "Calm down, I know what I'm doing!"
    if is_question(hey_bob_stripped):
        return "Sure."
    if is_yelling(hey_bob_stripped):
        return "Whoa, chill out!"
    if is_silence(hey_bob_stripped):
        return "Fine. Be that way!"
    return "Whatever."
