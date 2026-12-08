''''''

def is_pangram(sentence):
    '''function of pangram'''
    sentence = sentence.lower()
    for letter in "abcdefghijklmnopqrstuvwxyz":
        if letter not in sentence:
            return False
    return True