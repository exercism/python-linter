def is_isogram(phrase):
    phrase = phrase.lower()
    unique_letters = set([letter for letter in phrase if letter.isalpha()])
    for letter in unique_letters:
        if phrase.count(letter) > 1:
            return False
        
    return True