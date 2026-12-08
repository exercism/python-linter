"""
    Function to figure out if a sentence is a pangram.

    A pangram is a sentence using every letter of the alphabet at least once. 
    It is case insensitive, so it doesn't matter if a letter is lower-case (e.g. k) 
    or upper-case (e.g. K).

    For this exercise, a sentence is a pangram if it contains each of the 26 letters 
    in the English alphabet.
"""

import string, re

def is_pangram(sentence):
    """
    Function that checks if a sentence is a pangram.

    Parameters:
        sentence(str): a sentence
    Returns:
        bool: true if a pangram else false.
    """
    ascii_letters = set(string.ascii_lowercase)
    unique_letters = set(re.findall(r"[a-zA-Z]", sentence.lower()))
    return ascii_letters == unique_letters