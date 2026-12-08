def reverse(text):
    """Module for reversing strings."""
    reversed= ""
    for letter in text:
        reversed = letter + reversed
    return reversed
    
