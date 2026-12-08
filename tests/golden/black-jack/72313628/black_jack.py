"""Functions to help play and score a game of blackjack."""


def value_of_card(card):
    """Determine the scoring value of a card."""
    if card in ["K", "Q", "J"]:
        return 10
    elif card == "A":
        return 1
    else:
        return int(card)


def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand"""
    if card_one in ["K", "Q", "J", "10"] and card_two in ["K", "Q", "J", "10" ] or card_one == card_two :
        return card_one, card_two
    elif card_one in ["K", "Q", "J", 10] and card_two not in ["K", "Q", "J", 10 ] :
        return card_one
    elif card_one not in ["K", "Q", "J", 10] and card_two in ["K", "Q", "J", 10 ] :
        return card_two
    elif card_one == "A" != card_two:
        return card_two
    elif card_two == "A" != card_one:
        return card_one
    elif int(card_one) > int(card_two):
        return card_one
    elif int(card_two) > int(card_one):
        return card_two
    

def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card"""
    if card_one in ["K", "Q", "J", 10] and card_two in ["K", "Q", "J", 10] :
        return 1
    elif card_one in ["K", "Q", "J", 10] != card_two or  card_two in ["K", "Q", "J", 10] != card_one:
        return 1
    elif card_one == "A" != card_two:
        return 1
    elif card_two == "A" != card_one:
        return 1
    elif card_one == "A" == card_two:
        return 1
    elif int(card_one) + int(card_two) > 10 :
        return 1
    elif int(card_one) + int(card_two) <= 10  :
        return 11

    
def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack' """
    blackjack = card_one == 'A' and str(card_two) in ['K', 'Q', 'J', '10'] or card_two == 'A' and str(card_one) in ['K', 'Q', 'J', '10'] 
    return blackjack


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands"""
    if card_one in ['K', 'Q', 'J' ] and card_two in ['K', 'Q', 'J' ]:
        two_separate_hands = True 
    elif card_one == 'A' == card_two:
        two_separate_hands = True
    elif card_one != 'A' and card_one == card_two:
        two_separate_hands = True
    elif card_two != 'A' and card_two == card_one:
        two_separate_hands = True
    else:
        two_separate_hands = False
    return two_separate_hands


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet"""
    if card_one in ['K', 'Q', 'J', 10 ] and card_two == 1 \
    or card_two in ['K', 'Q', 'J', 10 ] and card_one == 1 \
    or card_one == '5' and card_two == '4' \
    or card_two == '5' and card_one == '4' \
    or card_one == "A" and str(card_two) in ['K', 'Q', 'J', '10', '9', '8'] \
    or card_two == "A" and str(card_one) in ['K', 'Q', 'J', '10', '9', '8'] :
        return True 
    else: 
        return False