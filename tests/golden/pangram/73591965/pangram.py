import re

def is_pangram(sentence):
    """check if all 26 letter were used, can check using set. but first need to remove all the white space characters and normalize the letters into lower case"""
    golden_set = set("abcdefghijklmnopqrstuvwxyz")

    clean_sen = sentence.strip().lower()
    clean_split = [p for p in re.split(r"[_\s]+",clean_sen) if p]
    clean_sen = "".join(clean_split) #remove the whitespace characters in between words
    letter_set = set(clean_sen)
    
    #no need to overcomplicated the problem, the key is to check if the final set has all the 26 letters instead of trying to strip every other characters from the set.
    return True if golden_set <= letter_set else False
