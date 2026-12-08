"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    lis=[]
    for i in range(3):
        lis.append(number+i)
    return lis
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """

    pass


def concatenate_rounds(rounds_1, rounds_2):
    r3=rounds_1+rounds_2
    return r3
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """

    pass


def list_contains_round(rounds, number):
    for i in rounds:
        if i==number:
            return True
        
    return False
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """

    pass


def card_average(hand):
    return sum(hand)/len(hand)
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """

    pass

import math
def approx_average_is_average(hand):
    a1=(hand[0]+hand[-1])/2
    a2=math.floor(len(hand)/2)
    a3=hand[a2]
    avg_all = sum(hand) / len(hand)
    return a1==avg_all or a3==avg_all  
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """

    pass


def average_even_is_average_odd(hand):
    evens = [x for x in hand if x % 2 == 0]
    odds = [y for y in hand if y % 2 == 1]   
    if not evens or not odds:
        return True
    a1= sum(evens) / len(evens)
    a2=sum(odds) / len(odds)
    return a1==a2
   
            
            
        
        
        
        
        
    
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """

    pass


def maybe_double_last(hand):
    if hand[-1]==11:
        hand[-1]=11*2
        return hand
    else:
        return hand
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """

    pass
