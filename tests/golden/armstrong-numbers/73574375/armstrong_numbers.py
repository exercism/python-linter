"""This module checks for Armstrong Numbers.

Armstrong numbers are numbers who is the the sum of its own digits 
each raised to the power of the number of digits.
"""

def is_armstrong_number(number):
    """Checks whether a given number is an Armstrong Number.
    
    Params:
        number (int) - the number to check
    Returns:
        bool - True if the number is an Armstrong number. False if not.
    """
    string_of_digits = str(number)
    number_of_digits = len(string_of_digits)

    # Calculate the sum of digits each raised to the power of the number of digits.
    armstrong_value_of_number = sum(map(lambda digit: int(digit) ** number_of_digits, string_of_digits))

    return armstrong_value_of_number == number
