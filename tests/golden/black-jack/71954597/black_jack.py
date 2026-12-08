def value_of_card(card):
    """Determine the scoring value of a card."""
    
    if card in ('J','Q','K'):
        return 10
    elif card == 'A':
        return 1
    return int(card)

def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand."""

    def valore_carta(carta):
        valori = {'A':1,
                 'K':10,
                 'J':10,
                 'Q':10}
        if carta in valori:
            return valori[carta]
        else:
            return int(carta)   

    carta1 = valore_carta(card_one)        
    carta2 = valore_carta(card_two)
    
    if carta1 == carta2:
        return card_one, card_two
    elif carta1 > carta2:
        return card_one
    return card_two    

def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card."""

    def valore_carta(card):
        if card in ('K','Q','J'):
            return 10
        elif card == 'A':
            return 11
        else:
            return int(card)
    
    carta1 = valore_carta(card_one)
    carta2 = valore_carta(card_two)
    
    if carta1 == 11 or carta2 == 11:
        return 1
    if carta1 + carta2 <= 10:
        return 11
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
    def valore_carta(card):
            if card in ('K','Q','J'):
                return 10
            elif card == 'A':
                return 1
            else:
                return int(card)     

    carta1 = valore_carta(card_one)        
    carta2 = valore_carta(card_two)
                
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
