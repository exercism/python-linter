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
    round = list(range(number,number+3))
    return round 

def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """

    total_list = rounds_1 + rounds_2
    return total_list 

def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """
    count = 0
    for value in rounds:
        if value == number:
            count+=1
    if count>0:
        return True
    else:
        return False 
    

def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """
    sum_of_hand = 0
    length = 0
    sum_of_hand = sum(hand)
    length = len(hand) 
    average_value = sum_of_hand/length 
    return average_value
    


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """

    #median
    length = 0 
    length = len(hand) 
    median_index = length//2
    median_value = hand[median_index]

    #average of first and last number 
    average = (hand[0]+hand[-1])/2
    
    if median_value == card_average(hand):
        return True
    elif average == card_average(hand):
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

    even_cards = hand[::2]
    odd_cards = hand[1::2]

    even_average = sum(even_cards) / len(even_cards)
    odd_average = sum(odd_cards) / len(odd_cards)

    return even_average == odd_average


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """

    if hand[-1] == 11:
        hand[-1] = 22
    return hand 
