import re

def is_isogram(phrase):
    phrase = re.sub(r'[^a-zA-Z]', '', phrase.lower())
    return all(phrase.count(letter) == 1 for letter in phrase);
