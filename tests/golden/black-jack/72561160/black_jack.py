"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    if card == 'J' or card == 'Q' or card == 'K': return 10
    if card == 'A': return 1
    elif 2 <= int(card) <= 10: return int(card)

    pass


def higher_card(card_one, card_two):
    '''
    v1 = value_of_card(card_one)
    v2 = value_of_card(card_two)
    if v1 == v2: return card_one, card_two
    if v1 > v2: return card_one
    else:
        return card_two
    '''

    if card_one.isdigit():
        v1 = int(card_one)
    elif card_one == 'A':
        v1 = 1
    else:
        v1 = 10;'j','q','k' '-' 'валет дама король'
    
    if card_two.isdigit():
        v2 = int(card_two)
    elif card_two == 'A':
        v2 = 1
    else:
        v2 = 10

    if v1 == v2: return card_one, card_two
    elif v1 > v2: return card_one
    else: return card_two

        
def value_of_ace(card_one, card_two):
    sum = 0
    v1 = value_of_card(card_one)
    v2 = value_of_card(card_two)
    if card_one == 'A' or card_two == 'A':
        return 1
    else:
        sum = v1 + v2 + 11
        if sum <= 21:
            return 11
        else:
            return 1
    






    
    pass


def is_blackjack(card_one, card_two):
    if (card_one == 'A') and (card_two == 'J' or card_two == 'Q' or card_two == 'K') or (card_two == 'A') and (card_one == 'J' or card_one == 'Q' or card_one == 'K') or (card_one == '10') and (card_two == 'A'):
        return True
    else:
        return False
    pass


def can_split_pairs(card_one, card_two):
    v1 = value_of_card(card_one)
    v2 = value_of_card(card_two)
    if v1 == v2:
        return True
    else:
        return False
    pass


def can_double_down(card_one, card_two):
    v1 = value_of_card(card_one)
    v2 = value_of_card(card_two)
    sum = v1 + v2
    if sum == 9 or sum == 10 or sum == 11: return True
    else:
        return False
        

    
    pass
