'''
This program tests if a word or phrase is an isogram (contains no letter repeats.)

    Args: 
        phrase(str): word or phrase to be tested

    Returns:
        bool: True for success, False otherwise.
'''

def is_isogram(phrase):
    '''
    Creates a dictionary to count the occurance of each letter in phrase. If a letter occurs multiple times, returns false. If there are no duplicates, returns true.
    '''
def is_isogram(phrase):
    letters = set()

    for letter in phrase.lower():
        if letter.isalpha():
            if letter in letters:
                return False
            letters.add(letter)

    return True
    
