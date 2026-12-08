def is_isogram(phrase):
    phrase = phrase.lower()
    words = []
    for letter in phrase:
        if letter in (" ", "-"):
            continue
        elif letter in words:
            return False
        else:
            words.append(letter)
    
    return True
