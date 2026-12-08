def value_of_card(card):
    """Determine the scoring value of a card."""
    if card in ('J','Q','K'):
        return 10
    elif card == 'A':
        return 1
    return int(card)

def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand."""
    if card_one in ('2','3','4','5','6','7','8','9') and card_two in ('J','K','Q','10'):  
        return card_two
    if card_two in ('2','3','4','5','6','7','8','9') and card_one in ('J','K','Q','10'):
        return card_one
    if card_one in ('J','K','Q','10') and card_two in ('J','K','Q','10'):
        return card_one, card_two         
    if card_one > card_two and card_one != 'A':
        return card_one
    if card_one < card_two and card_two != 'A':
        return card_two    
    if card_one == card_two:
        return card_one,card_two
    if card_one == 'A' and card_two in ('2','3','4','5','6','7','8','9','10','J','K','Q'):
        return card_two
    if card_two == 'A' and card_one in ('2','3','4','5','6','7','8','9','10','J','K','Q'):
        return card_one

def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card."""
    carta1,carta2 = 0 , 0
    if card_one in ('K','Q','J'):
        carta1 = 10
    if card_one == 'A':
        carta1 = 11
    if card_two in ('K','Q','J'):
        carta2 = 10
    if card_two == 'A':
        carta2 = 11
    if card_one in ('2','3','4','5','6','7','8','9','10'):  
        carta1 = int(card_one)    
    if card_two in ('2','3','4','5','6','7','8','9','10'):  
        carta2 = int(card_two)

    if carta1 == 11 or carta2 == 11:
        return 1
    
    if carta1 + carta2 <= 10:
        return 11
    else:
        return 1

def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'."""
    if card_one == 'A' and card_two in ('10','J','K','Q'):
        return True
    if card_two == 'A' and card_one in ('10','J','K','Q'):  
        return True
    return False     

def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands."""
    if card_one in ('2','3','4','5','6','7','8','9','10'):
        carta1 = int(card_one)
    if card_one == 'A':
        carta1 = 1
    if card_one in ('J','K','Q'):
        carta1 = 10
    if card_two in ('2','3','4','5','6','7','8','9','10'):    
        carta2 = int(card_two)
    if card_two == 'A':
        carta2 = 1    
    if card_two in ('J','K','Q'):
        carta2 = 10       

    if carta1 == carta2:
        return True
    return False    


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet."""
    valori={'A':1,
           'K':10,
           'Q':10,
           'J':10}
    
    if card_one in valori:
        carta1 = valori[card_one]
    else:
        carta1 = int(card_one)
    if card_two in valori:
        carta2 = valori[card_two]
    else:
        carta2 = int(card_two)    

    if carta1 + carta2 in (9,10,11):
        return True
    return False    
