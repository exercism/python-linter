import re
def is_isogram(phrase):
    lowercased = [char.lower() for char in phrase if char.isalpha()]
    return len(lowercased) == len(set(lowercased))