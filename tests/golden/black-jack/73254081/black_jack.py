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

    if card == "J" or card == "Q" or card == "K":
        value = 10
    elif card == "A":
        value = 1
    else:
        value = int(card)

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

    value_card_one = value_of_card(card_one)
    value_card_two = value_of_card(card_two)

    if value_card_one > value_card_two:
        return card_one
    elif value_card_one < value_card_two:
        return card_two
    elif card_one == '1' and card_two == 'A' or card_one == 'A' and card_two == '1':
        return 'A'
    elif card_one == 'A' and card_two == 'A':
        return ('A','A')
    elif value_card_one == value_card_two:
        return (card_one, card_two)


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

    value_card_one = value_of_card(card_one)
    value_card_two = value_of_card(card_two)

    if value_card_one + value_card_two > 10:
        ace = 1
    elif card_one == 'A' or card_two == 'A':
        ace = 1
    elif (value_card_one + value_card_two) <= 10:
        ace = 11
   
    return ace
    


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

    value_card_one = value_of_card(card_one)
    value_card_two = value_of_card(card_two)

    if card_one == 'A' and value_card_two == 10:
        blackjack = True
    elif card_two == 'A' and value_card_one == 10:
        blackjack = True
    else:
        blackjack = False

    return blackjack


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """

    value_card_one = value_of_card(card_one)
    value_card_two = value_of_card(card_two)

    
    if value_card_one == value_card_two:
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

    value_card_one = value_of_card(card_one)
    value_card_two = value_of_card(card_two)


    #redefining the value of a card if it is an Ace    
    if card_one == 'A':
        value_card_one = value_of_ace(card_one, card_two)
    elif card_two == 'A':
        value_card_two = value_of_ace(card_one, card_two)
    else:
        pass

    if 9 <= value_card_one + value_card_two <= 11:
        return True
    else:
        return False

    
    
