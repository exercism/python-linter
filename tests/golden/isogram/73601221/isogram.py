def is_isogram(phrase):
    i = 0 
    new_phrase = phrase.replace('-','').replace(' ', '').lower()
    for letter in new_phrase:
        if new_phrase.count(letter) > 1:
            return False

    return True



print(is_isogram("ang-ol-a"))