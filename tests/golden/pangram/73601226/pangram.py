import string

def is_pangram(sentence):
    letters = [ch for ch in sentence.lower() if ch.isalpha()]
    english_chars = list(string.ascii_lowercase)

    for char in english_chars:
        if char not in letters:
            return False

    return True