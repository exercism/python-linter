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

    if(card.isdigit()):
        card = int(card)
        if(card<=10 and card>=2):
            return card
    elif(card=='J'):
        return 10
    elif(card=='Q'):
        return 10
    elif(card=='K'):
        return 10
    elif(card=='A'):
        return 1
        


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

    if(card_one.isdigit()):
        card_one_value=int(card_one)

    if(card_two.isdigit()):
        card_two_value=int(card_two)

    if card_one in ("J", "Q", "K"):
        card_one_value = 10

    if card_two in ("J", "Q", "K"):
        card_two_value = 10

    if(card_one=='A'):
        card_one_value=1

    if(card_two=='A'):
        card_two_value=1

    if(card_one_value>card_two_value):
        return str(card_one)
    elif(card_one_value<card_two_value):
        return str(card_two)
    else:
        return str(card_one), str(card_two)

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

    if(card_one.isdigit()):
        card_one_value=int(card_one)

    if(card_two.isdigit()):
        card_two_value=int(card_two)

    if card_one in ("J", "Q", "K"):
        card_one_value = 10

    if card_two in ("J", "Q", "K"):
        card_two_value = 10

    if(card_one=='A'):
        card_one_value=11

    if(card_two=='A'):
        card_two_value=11

    if card_one_value + card_two_value <= 10:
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

    if(card_one.isdigit()):
        card_one_value=int(card_one)

    if(card_two.isdigit()):
        card_two_value=int(card_two)

    if(card_one in "J", "Q", "K"):
        card_one_value=10

    if(card_two in "J", "Q", "K"):
        card_two_value=10

    if(card_one=='A'):
        card_one_value=11

    if(card_two=='A'):
        card_two_value=11

    if(card_one_value+card_two_value==21):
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

    if(card_one in ("J", "Q", "K")):
        card_one = 10

    if(card_two in ("J", "Q", "K")):
        card_two = 10

    if(card_one==card_two):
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

    if(card_one.isdigit()):
        card_one_value=int(card_one)
        
    if(card_two.isdigit()):
        card_two_value=int(card_two)
        
    if(card_one in ("J", "Q", "K")):
        card_one_value = 10

    if(card_two in ("J", "Q", "K")):
        card_two_value = 10

    if(card_one=='A'):
        card_one_value = 1

    if(card_two=='A'):
        card_two_value = 1

    if(card_one_value+card_two_value <= 11 and card_one_value+card_two_value >=9):
        return True
    else:
        return False