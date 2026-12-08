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
    if card == 'J' or card == 'Q' or card == 'K':
        return 10 
    elif card == 'A':
        return 1
    else:
        return int(card)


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

    if card_one == 'J' or card_one == 'Q' or card_one == 'K':
        card_one_value = 10
    elif card_one == 'A':
        card_one_value = 1
    else:
        card_one_value = int(card_one)

    if card_two == 'J' or card_two == 'Q' or card_two == 'K':
        card_two_value = 10
    elif card_two == 'A':
        card_two_value = 1
    else:
        card_two_value = int(card_two)

    if card_one_value > card_two_value:
        return card_one
    elif card_one_value < card_two_value:
        return card_two 
    else:
        return card_one,card_two
    

    

    pass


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

    if card_one == 'J' or card_one == 'Q' or card_one == 'K':
        card_one_value = 10
    elif card_one == 'A':
        card_one_value = 11
    else:
        card_one_value = int(card_one)
    
    if card_two == 'J' or card_two == 'Q' or card_two == 'K':
        card_two_value = 10
    elif card_two == 'A':
        card_two_value = 11
    else:
        card_two_value = int(card_two)

    total = card_one_value + card_two_value

    if total >= 11:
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
    if card_one == 'J' or card_one == 'Q' or card_one == 'K':
        card_one_value = 10
    elif card_one == 'A':
        card_one_value = 11
    else:
        card_one_value = int(card_one)
        
    if card_two == 'J' or card_two == 'Q' or card_two == 'K':
        card_two_value = 10
    elif card_two == 'A':
        card_two_value = 11
    else:
        card_two_value = int(card_two)
    
    total = card_one_value + card_two_value

    if total == 21:
        return True
    return False


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """
    if card_one == 'J' or card_one == 'Q' or card_one == 'K' and card_two == 'J' or card_two == 'Q' or card_two == 'K':
        return True
    elif card_one == '6' and card_two == '6' or card_one == 'A' and card_two == 'A':
        return True
    return False


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """
    if card_one == 'J' or card_one == 'Q' or card_one == 'K':
        card_one_value = '10'
    else:
        card_one_value = card_one
        
    if card_two == 'J' or card_two == 'Q' or card_two == 'K':
        card_two_value = '10'
    else:
        card_two_value = card_two

    if card_one_value == 'A' and card_two_value != '8' and card_two_value != '9' and card_two_value != '10':
        card_one_value = '11'
    elif card_one_value == 'A':
        card_one_value = '1'
    else:
        card_one_value = card_one_value

    if card_two_value == 'A' and card_one_value != '8' and card_one_value != '9' and card_one_value != '10':
        card_two_value = '11'
    elif card_two_value == 'A':
        card_two_value = '1'
    else:
        card_two_value = card_two_value

    total = int(card_one_value) + int(card_two_value)

    if total == 9 or total == 10 or total == 11:
        return True
    return False
    