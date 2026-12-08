def is_isogram(phrase):

    phrase = phrase.replace(" ", "")
    phrase = phrase.replace("-", "")

    letters = {}

    for letter in phrase:
        letter = letter.lower()
        if letter in letters.keys():
            letters[letter] += 1
        else:
            letters[letter] = 1
    
    if any([x > 1 for x in letters.values()]):
        return False
    
    return True
