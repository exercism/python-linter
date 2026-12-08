"""Detect if a code verifies the ISBN 10 standard"""
import math

def parse(my_str):
    """Remove the - from my_str and return the new parsed string"""
    
    str_list = my_str.split("-")
    parsed_str = ""
    for chunk in str_list:
        parsed_str += chunk    
    return parsed_str

def check_validity(isbn):
    """Apply the validity check to the isbn string"""

    def _map_values(char):
        """If the last character is X, it is mapped to 10"""
        return int(char) if char.isdigit() else 10
    
    multipliers = range(10,0,-1)
    digits = [int(digit) for digit in isbn[:-1]]
    digits.append(_map_values(isbn[-1]))
    terms = [digit*multiplier for digit,multiplier in zip(digits,multipliers)]
    total = math.fsum(terms)
    return total % 11 == 0

def is_valid(isbn):
    """Given a string, return True if it is an ISBN 10 identification number"""

    isbn = isbn.strip()
    if not isbn:
        return False
    if not isbn[-1].isdigit() and isbn[-1] != "X":
        return False
    parsed_str = parse(isbn)
    if not parsed_str[:-1].isdigit() or len(parsed_str) != 10:
        return False
    return check_validity(parsed_str)
    
