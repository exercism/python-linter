def is_pangram(sentence):
    alphabets=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","x","y","z"]
    sentence_set = set([char for char in sentence.lower() if char.isalpha()])
    if sentence_set >= set(alphabets):
        return True
    return False
