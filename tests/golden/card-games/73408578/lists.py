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

    return [number, number + 1, number + 2]


def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """

    return rounds_1 + rounds_2


def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """

    try:
        rounds.index(number)
        return True
    except:
        return False


def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """

    sum = 0
    for item in hand:
        sum += item
    return sum / len(hand)


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """

    avg = card_average(hand)
    edge_avg = (hand[0] + hand[len(hand) - 1]) / 2

    sorted_nums = sorted(hand)
    n = len(sorted_nums)
    mid = n // 2

    if n % 2 == 1:
        med = float(sorted_nums[mid])
    else:
        med = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0
    
    return edge_avg == avg or med == avg


def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """

    even_sum = 0
    even_count = 0
    odd_sum = 0
    odd_count = 0
    
    for index in range(0, len(hand)):
        if index % 2 == 1:
            odd_count += 1
            odd_sum += hand[index]
        else:
            even_count += 1
            even_sum += hand[index]

    even_avg = even_sum / even_count
    odd_avg = odd_sum / odd_count

    return even_avg == odd_avg


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """

    result = []
    hand_size = len(hand)
    for index in range(0, hand_size):
        item = hand[index]
        if index == hand_size - 1 and item == 11:
            result.append(item * 2)
        else:
            result.append(item)
        
    return result
