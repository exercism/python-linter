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

    face_card = ['J', 'Q', 'K']
    ace_card = 'A'
    if card in face_card:
        return int(10)
    elif card == ace_card:
        return int(1)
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

    face_card = ['J', 'Q', 'K']
    ace_card = 'A'

    if card_one in face_card and card_two in face_card:
        return (card_one, card_two)
    elif card_one in face_card and card_two not in face_card:
        if card_two == '10':
            return (card_one, card_two)
        else:
            return card_one
    elif card_one not in face_card and card_two in face_card:
        if card_one == '10':
            return(card_one, card_two)
        else:
            return card_two
    elif card_one != ace_card and card_two == ace_card:
        return card_one
    elif card_one == ace_card and card_two != ace_card:
        return card_two
    elif card_one == card_two:
        return (card_one, card_two)
    else:
        if int(card_one) > int(card_two):
            return card_one
        else:
            return card_two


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

    face_card = ['J', 'Q', 'K']
    ace_card = 'A'
    ace_one = 1
    ace_eleven = 11

    if card_one in face_card or card_two in face_card:
        return ace_one
    elif card_one == ace_card or card_two == ace_card:
        return ace_one
    elif card_one == '10' or card_two == '10':
        return ace_one
    elif (int(card_one) + int(card_two)) > 10:
        return ace_one
    else:
        return ace_eleven
        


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

    value_10 = ['J', 'K', 'Q', '10']

    if card_one in value_10 and card_two == 'A':
        return True
    elif card_one == 'A' and card_two in value_10:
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

    qualifies_for_pair = ['J', 'Q', 'K', 'A']

    if card_one in qualifies_for_pair and card_two in qualifies_for_pair:
        return True
    elif card_one == card_two:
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

    value_10 = ['J', 'K', 'Q', '10']

    if card_one in value_10 and card_two == 'A':
        return True
    elif card_one == 'A' and card_two == 'A':
        return False 
    elif card_one == 'A' and card_two != 'A':
        return True
    elif card_one != 'A' and card_two == 'A':
        return True
    elif card_one not in value_10:
        if card_two not in value_10:
            sum = int(card_one) + int(card_two)
            if sum <= 10:
                return True
    else:
        return False
        
