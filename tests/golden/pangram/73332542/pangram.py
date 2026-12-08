def is_pangram(sentence):
    import string 
    for letter in string.ascii_lowercase:
        if letter in sentence.lower():
            continue 
        else:
            return False
    return True
    
