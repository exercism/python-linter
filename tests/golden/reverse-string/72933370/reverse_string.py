"""
My attempt at creating a function that returns a reversal of the text inputted.
"""

def reverse(text):
    """
    This function reverses text inputted by creating a
    list and iterating through that list to add each 
    letter to an empty string value.

    Parameters:
    text (str): Text the user would like reversed

    Returns:
    reversed (str): The text but reversed.
    """
    reversed_text = ''
    for letter in text[::-1]:
        reversed_text += letter
    return reversed_text