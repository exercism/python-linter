def is_pangram(sentence):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    for letter in alphabet:
        if letter in sentence.lower():
            continue
        else:
            return False
    return True
        