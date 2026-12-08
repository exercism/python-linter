"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.
    """
    royals = ['J', 'Q', 'K']
    numbers = {'2' : 2, '3' : 3, '4' : 4, '5' : 5, '6' : 6, '7' : 7, '8' : 8, '9' : 9, '10' : 10}
    value = 0
    
    if card in royals:
        value = 10
    
    elif card == 'A':
        value = 1
    
    elif card in numbers:
        value = numbers[card]

    return value
        

def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """

    value_1 = value_of_card(card_one)
    value_2 = value_of_card(card_two)
    high_card_list = []
    
    if value_1 > value_2:
        return card_one

    elif value_2 > value_1:
        return card_two

    elif value_1 == value_2:
        high_card_list.append(card_one)
        high_card_list.append(card_two)

    return tuple(high_card_list)       
        

def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        int: Either 1 or 11, which is the value of the upcoming ace card.
    """
    if card_one == 'A' or card_two == 'A':
        return 1

    value_1 = value_of_card(card_one)
    value_2 = value_of_card(card_two)

    if (value_1 + value_2) > 10:
        return 1

    else:
        return 11
        




def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        bool: Is the hand is a blackjack (two cards worth 21).
    """

    ten_cards = ['J', 'Q', 'K', '10']

    if card_one in ten_cards and card_two == 'A' or card_two in ten_cards and card_one == 'A':
        return True

    else:
        return False



def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """

    value_1 = value_of_card(card_one)
    value_2 = value_of_card(card_two)

    if  value_1 == value_2:
        return True

    else:
        return False


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """

    value_1 = value_of_card(card_one)
    value_2 = value_of_card(card_two)
    card_total = value_1 + value_2
    can_double = [9, 10, 11]

    if  card_total in can_double:
        return True

    else:
        return False
