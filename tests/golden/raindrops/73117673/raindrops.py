"""
Module to contains a function to convert a number 
into it's corresponding raindrop sound.
"""


def convert(number: int) -> str:
    """Convert number into it's corresponding raindrop sound.
 
    Parameters:
        number: Value to convert to raindrop sound.
 
    Returns:
        the raindrop sound the number makes.
    """    
    sounds = {3: 'Pling',
              5: 'Plang', 
              7: 'Plong'}
    
    results = ''.join(sounds[divisor] for 
                      divisor, sound in sounds.items()
                      if number % divisor == 0)

    return results or str(number)
    