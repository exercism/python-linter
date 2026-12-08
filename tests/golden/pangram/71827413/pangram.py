def is_pangram(sentence):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    letters = set([x.lower() for x in sentence if x.isalpha()])
    return len(letters) == 26