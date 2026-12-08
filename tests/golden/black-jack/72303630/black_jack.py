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
        return int(card)
    elif(card in ["K","J","Q"]):
        return 10
    else:
        return 1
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
    cards=[card_one,card_two]
    values=[]
    for i in cards:
        if(i.isdigit()):
            values.append(int(i))
        elif(i in "KQJ"):
            values.append(10)
        else:
            values.append(1)
    a,b=values
    if(a>b):
        return card_one
    elif(b>a):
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
    cards=[card_one,card_two]
    values=[]
    for i in cards:
        if(i.isdigit()):
            values.append(int(i))
        elif(i in "KQJ"):
            values.append(10)
        else:
            values.append(11)
    a,b=values 
    sum=a+b
    if(sum+11>21):
        return 1
    else:
        return 11
    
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
    
    cards=[card_one,card_two]
    values=[]
    for i in cards:
        if(i.isdigit()):
            values.append(int(i))
        elif(i in "KQJ"):
            values.append(10)
        elif(i=="A"):
            values.append(11)
    a,b=values
    sum=a+b
    if(sum==21):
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
    cards=[card_one,card_two]
    values=[]
    for i in cards:
        if(i.isdigit()):
            values.append(int(i))
        elif(i in "KQJ"):
            values.append(10)
        else:
            values.append(1)
    a,b=values
    if(a==b):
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
    cards=[card_one,card_two]
    values=[]
    for i in cards:
        if(i.isdigit()):
            values.append(int(i))
        elif(i in "KQJ"):
            values.append(10)
        else:
            values.append(1)
    a,b=values
    sum=a+b
    if(sum in [9,10,11]):
        return True
    else:
        return False
    pass
