def is_isogram(phrase):
    phrase = phrase.lower()
    words = []
    for letter in phrase:
        if letter in (" ", "-"):
            continue
        elif letter in words:
            return False
        elif letter in phrase:
            words.append(letter)
    else:
        return True
