"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):

    return list((number,number+1,number+2))
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """



def concatenate_rounds(rounds_1, rounds_2):

    return rounds_1+rounds_2
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """




def list_contains_round(rounds, number):

    if number in rounds:
        return True
    else:
        return False
    
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """



def card_average(hand):

    return sum(hand)/len(hand)
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """

    pass


def approx_average_is_average(hand):

    if ((hand[0]+hand[-1])/2 == card_average(hand)) or (hand[len(hand)//2] == card_average(hand)):
        return True
    else:
        return False
        
    
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """



def average_even_is_average_odd(hand):
    sum_even = 0
    sum_odd = 0
    len_even =0
    len_odd = 0

    for i in range(0,len(hand),2):
        len_even = len_even+1
        sum_even = sum_even+hand[i]

    for j in range(1,len(hand),2):
        len_odd = len_odd+1
        sum_odd = sum_odd + hand[j]

    if (sum_even/len_even == sum_odd/len_odd):
        return True
    else:
        return False
        
    
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """

    


def maybe_double_last(hand):

    if hand[-1] == 11:
        return hand[:-1]+[22]
    else:
        return hand
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """

    pass
