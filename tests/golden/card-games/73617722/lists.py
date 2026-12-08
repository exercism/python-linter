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

    return [number, number+1, number+2]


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

    i = 0
    check = False
    while (i<len(rounds)):
        if rounds[i] == number:
            check = True
            break
        i += 1
    return check
    
        


def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """

    i = 0
    sum = 0
    while (i<len(hand)):
        sum += hand[i]
        i += 1
    return sum/len(hand)


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """

    if len(hand) % 2 == 0:
        if (hand[0] + hand[-1]) /2 == card_average(hand):
            return True
        else:
            return False
    else:
        i = int(len(hand)/2)
        if hand[i] == card_average(hand):
            return True
        elif (hand[0] + hand[-1]) /2 == card_average(hand):
            return True
        else:
            return False
            


def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """

    i = 0
    count_e = 0
    count_o = 0
    sum_e = 0
    sum_o = 0
    while (i < len(hand)):
        if (i % 2 == 0):
            sum_e += hand[i]
            count_e += 1
        else:
            sum_o += hand[i]
            count_o += 1
        i += 1
    sum_e /= count_e
    sum_o /= count_o
    return sum_e == sum_o


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """

    if (hand[-1] == 11):
        hand[-1] *= 2
    return hand
        
