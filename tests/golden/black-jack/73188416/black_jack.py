"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    if card in ['K','Q','J']:
        return 10
    elif card=='A':
        return 1
    else:
        return int(card)

def higher_card(card_one, card_two):
    value_one=value_of_card(card_one)
    value_two=value_of_card(card_two)
    if value_one<value_two:
        return card_two
    elif value_one > value_two:
        return card_one
    else:
        return card_one,card_two



def value_of_ace(card_one, card_two):
    value_one=value_of_card(card_one)
    value_two=value_of_card(card_two)
    if not 'A' in [card_one,card_two]:
        if value_one+value_two+11>21:
            return 1
        else:
            return 11
    else:
        return 1
    

def is_blackjack(card_one, card_two):
    if card_one == 'A' and card_two in ['10', 'K', 'Q', 'J']:
        return True
    elif card_two == 'A' and card_one in ['10', 'K', 'Q', 'J']:
        return True
    else:
        return False


def can_split_pairs(card_one, card_two):
    value_one=value_of_card(card_one)
    value_two=value_of_card(card_two)
    if card_one in ['10', 'K', 'Q', 'J'] and card_two in ['10', 'K', 'Q', 'J']:
        return True
    elif value_one==value_two:
        return True
    else:
        return False    


def can_double_down(card_one, card_two):
    value_one=value_of_card(card_one)
    value_two=value_of_card(card_two)
    if 9<= value_one+value_two <=11:
        return True
    return False    

