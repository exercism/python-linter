import re

def is_valid(isbn: str) ->  bool:
    """Validates an ISBN-10 format and its mathematical checksum."""
    
    pattern = r"^\d-?\d{3}-?\d{5}-?[\dX]$"
    if not re.match(pattern, isbn):
        return False
    
    digits = [10 if digit == 'X' else int(digit) for digit in isbn if digit.isnumeric() or digit == 'X']
    if len(digits) != 10:
        return False

    counter = 10
    calc = 0
    for digit in digits:
        calc += digit * counter
        counter -= 1

    return calc % 11 == 0


import re
