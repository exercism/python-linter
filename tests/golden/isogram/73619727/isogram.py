def is_isogram(phrase):
    phrase_lower = phrase.lower()

    for letter in phrase_lower:
        if phrase_lower.count(letter) > 1 and letter.isalpha():
            return False
       
    return True
    
        

    