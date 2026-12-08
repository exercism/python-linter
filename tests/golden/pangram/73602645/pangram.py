def is_pangram(sentence):
    alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    lowercased = sentence.lower()
    has_alphabets = all(char in lowercased for char in alphabet)
    if has_alphabets == True:
        return True
    return False
