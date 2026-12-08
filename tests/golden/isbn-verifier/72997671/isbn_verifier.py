""" Determines if a given string is in valid isbn format."""

def is_valid(isbn):
    """ Doctstring.
    """
    letter_values = []
    result_number = 0
    
    for letter in isbn:
        if letter in "1234567890":
            letter_values.append(int(letter))
        elif letter == "X":
            if not len(letter_values) == 9:
                return False
            letter_values.append(10)
        elif letter == "-":
            continue
        else:
            return False

    if not len(letter_values) == 10:
        return False
        
    for formula_number in range(0, 10):
        result_number = result_number + letter_values[formula_number] * (10-formula_number)

    return result_number % 11 == 0