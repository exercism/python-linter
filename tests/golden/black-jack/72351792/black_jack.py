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

    face_cards=["J","Q","K"]
    ace_card="A"
    numerical_value="2" 

    if card in face_cards:
        return 10
    if card in ace_card:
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

    card_values={"A":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":10,"Q":10,"K":10}

    if card_values [card_one] > card_values[card_two]:
        return card_one
    elif card_values[card_one]< card_values[card_two]:
        return card_two
    return (card_one,card_two)
    

    
    

    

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
    def card_value(card):
        if card == "A":
            return 11
        elif card in ("J", "Q", "K"):
            return 10
        else:
            return int(card)

    total = card_value(card_one) + card_value(card_two)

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
    face_cards=["K","Q","J","10"]
    
    if card_one in face_cards and card_two is "A":
        return True
    if card_two in face_cards and card_one is "A":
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
    x= {"A":10,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9}
    y= {"A":10,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9}
    
    if card_one in x == card_two in y:
        return True
    elif card_one and card_two == card_one and card_two:
        return True
    elif card_one in ("J","Q","K") and card_two in ("J","Q","K"):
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
    x= {"A":10,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9}
    y= {"A":10,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9}

    # [A], [9] True
    # [A], [10] True
    # [A], [11]  True 
    
    # [ num] +[num]= 9
    # [num] + [num]= 10
    # [num] + [num]=11
    # [A] ,  [ face_cards]

    if card_one == "A" and card_two == "9":
         return True
    if card_one == "A" and card_two == "10":
         return True
    if card_one == "A" and card_two == "11":
         return True

    if card_two == "A" and card_one == "9":
         return True
    if card_two == "A" and card_one == "10":
         return True
    if card_two == "A" and card_one == "11":
         return True

    if card_one =="4" and card_two == "5":
        return True
   

    if card_one is "A" and card_two in ("J","Q","K"):
        return True
    if card_two is "A" and card_one in ("J","Q","K"):
        return True
    else:
        return False

    
    
    
        
        








    
    