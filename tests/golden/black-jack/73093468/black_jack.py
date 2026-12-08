"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card: str):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.
    """
    
    card = str(card)
    face_cards = ["J", "Q", "K"]
    ace = "A"
    numbers = ["1","2","3","4","5","6","7","8","9","10"]
    if card in face_cards:
        return 10
    elif card in ace:
        return 1
    elif card in numbers:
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
    card_one = str(card_one)
    card_two = str(card_two)
    face_cards = ["J", "Q", "K"]
    ace = "A"
    numbers = ["1","2","3","4","5","6","7","8","9","10"]
    
    if card_one in face_cards:
        card_one_value = 10
    elif card_one in ace:
        card_one_value = 1
    elif card_one in numbers:
        card_one_value = int(card_one)

    if card_two in face_cards:
        card_two_value = 10
    elif card_two in ace:
        card_two_value = 1
    elif card_two in numbers:
        card_two_value = int(card_two)

    if card_one_value > card_two_value:
        return card_one
    elif card_two_value > card_one_value:
        return card_two
    else:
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

    card_one = str(card_one)
    card_two = str(card_two)
    face_cards = ["J", "Q", "K"]
    ace = "A"
    numbers = ["1","2","3","4","5","6","7","8","9","10"]
    
    if card_one in face_cards:
        card_one_value = 10
    elif card_one in ace:
        card_one_value = 1
    elif card_one in numbers:
        card_one_value = int(card_one)

    if card_two in face_cards:
        card_two_value = 10
    elif card_two in ace:
        card_two_value = 1
    elif card_two in numbers:
        card_two_value = int(card_two)

    if card_one in ace or card_two in ace:
        return 1
    else:
        if card_one_value + card_two_value < 11:
            return 11
        elif card_one_value + card_two_value > 10 :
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

    card_one = str(card_one)
    card_two = str(card_two)
    face_cards = ["J", "Q", "K"]
    ace = "A"
    numbers = ["1","2","3","4","5","6","7","8","9","10"]
    
    if card_one in face_cards:
        card_one_value = 10
    elif card_one in ace:
        card_one_value = 1
    elif card_one in numbers:
        card_one_value = int(card_one)

    if card_two in face_cards:
        card_two_value = 10
    elif card_two in ace:
        card_two_value = 1
    elif card_two in numbers:
        card_two_value = int(card_two)

    if card_one in ace or card_two in ace:
        if card_one_value == 10 or card_two_value == 10:
            return True
        else: 
            return False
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

    card_one = str(card_one)
    card_two = str(card_two)
    face_cards = ["J", "Q", "K"]
    ace = "A"
    numbers = ["1","2","3","4","5","6","7","8","9","10"]
    
    if card_one in face_cards:
        card_one_value = 10
    elif card_one in ace:
        card_one_value = 1
    elif card_one in numbers:
        card_one_value = int(card_one)

    if card_two in face_cards:
        card_two_value = 10
    elif card_two in ace:
        card_two_value = 1
    elif card_two in numbers:
        card_two_value = int(card_two)

    if card_one_value == card_two_value:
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

    card_one = str(card_one)
    card_two = str(card_two)
    face_cards = ["J", "Q", "K"]
    ace = "A"
    numbers = ["1","2","3","4","5","6","7","8","9","10"]
    
    if card_one in face_cards:
        card_one_value = 10
    elif card_one in ace:
        card_one_value = 1
    elif card_one in numbers:
        card_one_value = int(card_one)

    if card_two in face_cards:
        card_two_value = 10
    elif card_two in ace:
        card_two_value = 1
    elif card_two in numbers:
        card_two_value = int(card_two)

    if 8 < card_one_value + card_two_value < 12:
        return True
    else: 
        return False
