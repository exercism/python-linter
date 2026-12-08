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

    if card == 'J' or card == 'K' or card == 'Q':
        return 10
    elif card == 'A':
        return 1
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

    value_card_one = value_of_card(card_one)
    value_card_two = value_of_card(card_two)

    if value_card_one > value_card_two:
        return card_one
    elif value_card_two > value_card_one:
        return card_two
    elif value_card_one == value_card_two:
        return card_one, card_two
    
    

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
    limite = 21
    value_ace = 11
    value_card_one = value_of_card(card_one)
    value_card_two = value_of_card(card_two)
    total_em_mãos = value_card_one + value_card_two
    soma_valor_alto_as = total_em_mãos + 11
    
    if value_card_one == 1 or value_card_two == 1:
        value_ace = 1
        return value_ace 
    elif soma_valor_alto_as > limite:
        value_ace = 1
    return value_ace

    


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
    

    if value_card_one == 1 and value_card_two == 10: 
        is_blackjack = True
    elif value_card_one == 10 and value_card_two == 1:
        is_blackjack = True
    else:
        is_blackjack = False
    
    return is_blackjack
    
        
        
    
    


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

    if card_one == 'A':
        value_ace_one = value_of_ace(card_one, card_two)
        if value_ace_one == value_card_two:
            return True
        return False
    elif card_two == 'A':
        value_ace_two = value_of_ace(card_one, card_two)
        if value_ace_two == value_card_one:
            return True
        return False
        
    if value_card_one == value_card_two:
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

    soma = value_of_card(card_one) + value_of_card(card_two)
    if soma >= 9 and soma <= 11:
        return True
    else:
        return False


   


                                   
