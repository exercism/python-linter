"""
Instructions
Your task is to figure out if a sentence is a pangram.

A pangram is a sentence using every letter of the alphabet at least once. It is case insensitive, so it doesn't matter if a letter is lower-case (e.g. k) or upper-case (e.g. K).

For this exercise, a sentence is a pangram if it contains each of the 26 letters in the English alphabet.
"""
def is_pangram(sentence):
    """
    Pangram comes from Greek, παν γράμμα, pan gramma, which means "every letter".
    
    The best known English pangram is:
    
    The quick brown fox jumps over the lazy dog.
    """
    return len(set([char.lower() for char in sentence if char.isalpha()]))==26
