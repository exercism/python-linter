"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """

    return [number,number+1,number+2]


def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """

    return rounds_1+rounds_2


def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """

    return number in rounds


def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """

    return sum(hand)/len(hand)


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """

    actual_average=card_average(hand)
    first_last=(hand[0]+hand[-1])/2
    length=int(len(hand))
    if length%2:
        median=hand[(length-1)//2]
    else:
        median=(card_average[hand[length//2]+hand[(length-1)//2]])/2
    if actual_average==median or actual_average==first_last:
        return True
    return False
    
    


def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """

    odd_total=0
    even_total=0
    for (x,y) in enumerate(hand):
        if not x%2:
            odd_total+=y
        else:
            even_total+=y
    x=len(hand)
    if x%2:
        avg_odd=2*odd_total/(x+1)
        avg_even=2*even_total/(x-1)
    else: 
        avg_odd=2*odd_total/x
        avg_even=2*even_total/x
    return avg_odd==avg_even
        


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """

    if hand[-1]==11:
        hand[-1]=22
    return hand
