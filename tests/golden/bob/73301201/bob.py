def response(hey_bob):
    """
    """
    hey_bob = hey_bob.strip()

    match hey_bob:
        case _ if not hey_bob:
            return "Fine. Be that way!" 
        case _ if hey_bob.endswith("?") and hey_bob.isupper():
            return "Calm down, I know what I'm doing!" 
        case _ if hey_bob.endswith("?"):
            return "Sure."
        case _ if hey_bob.isupper():
            return "Whoa, chill out!" 
        case _ if hey_bob.endswith("?") and hey_bob.isupper():
            return "Calm down, I know what I'm doing!" 
        case _:
            return"Whatever." 
