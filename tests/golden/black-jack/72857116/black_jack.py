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
    if card.isalpha():
        if card.upper() in ['J','Q','K']:
            return 10
        else:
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
    # mapping = { 'J': 10, 'Q': 10, 'K': 10, 'A': 1 }
    # card_one_value = 0
    # card_two_value = 0
    # if card_one in mapping:
    #     card_one_value = mapping[card_one]
    # else
    #     card_one_value = int(card_one)

    # if card_two in mapping:
    #     card_two_value = mapping[card_two]
    # else:
    #     card_two_value = int(card_two)

    # if card_one_value > card_two_value:
    #     return card_one_value
    # elif card_one_value < card_two_value:
    #     return card_two_value
    # else:
    #     return (card_one_value, card_two_value)
    
    card_one_value = value_of_card(card_one)
    card_two_value = value_of_card(card_two)

    if card_one_value > card_two_value:
        return card_one
    elif card_one_value < card_two_value:
        return card_two
    else:
        return (card_one, card_two)

def value_of_ace(card_one, card_two):
    card_values = {'J': 10, 'Q': 10, 'K': 10, 'A': 11}

    if card_one in card_values:
        card_one_value = card_values[card_one]
    else:
        card_one_value = int(card_one)

    if card_two in card_values:
        card_two_value = card_values[card_two]
    else:
        card_two_value = int(card_two)

    total = card_one_value + card_two_value

    if total + 11 <= 21:
        return 11
    else:
        return 1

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
    mapping = {'J': 10, 'Q': 10, 'K': 10, 'A': 11}
    if card_one.upper() in mapping:
        card_one_value = mapping[card_one.upper()]
    else:
        card_one_value = int(card_one)

    if card_two.upper() in mapping:
        card_two_value = mapping[card_two.upper()]
    else:
        card_two_value = int(card_two)

    if card_one_value + card_two_value == 21:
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
    card_one_value = value_of_card(card_one)
    card_two_value = value_of_card(card_two)

    return card_one_value == card_two_value


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """
    card_one_value = value_of_card(card_one)
    card_two_value = value_of_card(card_two)

    sum = card_one_value + card_two_value
    return sum < 12 and sum > 8
        
        
    
