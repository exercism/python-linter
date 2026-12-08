import re

def is_isogram(phrase):
    only_letters_phrase = re.sub('\W+','', phrase)
    return len(set(only_letters_phrase.lower())) == len(only_letters_phrase.lower())
        
