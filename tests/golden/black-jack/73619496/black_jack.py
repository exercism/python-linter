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
    """test_data = [('2',2), ('5',5), ('8',8), ('J',10), ('K',10), ('Q',10), ('A',1)]
    for variant"""
    if card in ['K','Q','J','10']:
        return 10
    elif card == 'A':
        return 1
  
    else:
        return int(card)

    pass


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
    card_one_numeric = value_of_card(card_one)
    card_two_numeric= value_of_card(card_two)
    if card_one_numeric > card_two_numeric:
        return card_one
    elif card_one_numeric < card_two_numeric:
        return card_two
    else:
        return card_one, card_two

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
   
    card_one_numeric = value_of_card(card_one)
    card_two_numeric = value_of_card(card_two)
  
    if card_one == 'A' or card_two == 'A':
        ace=1
    elif card_one_numeric + card_two_numeric + 11 > 21 :
       ace=1
    else: 
       ace=11
    return ace
    pass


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
    card_one_numeric = value_of_card(card_one)
    card_two_numeric = value_of_card(card_two)
    if card_one == 'A' and card_two_numeric == 10 :
        return True
    elif card_one_numeric == 10 and card_two == 'A':
        return True
    else:
        return False

    pass


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """
    card_one_numeric = value_of_card(card_one)
    card_two_numeric = value_of_card(card_two)
    if card_one_numeric==card_two_numeric:
        return True
    else:
        return False

    pass


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """
    card_one_numeric = value_of_card(card_one)
    card_two_numeric = value_of_card(card_two)
    if card_one_numeric + card_two_numeric == 9 :
        return True
    elif card_one_numeric + card_two_numeric == 10:
        return True
    elif card_one_numeric + card_two_numeric ==11:
        return True
    else:
        return False

    pass
