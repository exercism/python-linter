def response(hey_bob):
    hey_bob = hey_bob.replace(" ", "")
    hey_bob = hey_bob.replace("\n", "")
    hey_bob = hey_bob.replace("\t", "")
    hey_bob = hey_bob.replace("\r", "")
    if hey_bob == "":
        return "Fine. Be that way!"
        
    has_upper = False
    for index, character in enumerate(hey_bob):
        if is_lower(character):
            break;
        if is_upper(character):
            has_upper = True
        if has_upper and index == len(hey_bob) - 1:
            return "Calm down, I know what I'm doing!" if hey_bob[-1] == '?' else "Whoa, chill out!"
            
    if hey_bob[-1] == '?':
        return "Sure."
        
    return "Whatever."

def is_lower(character : char):
    return 'a' <= character <= 'z'

def is_upper(character : char):
    return 'A' <= character <= 'Z'