"""Functions to help play and score a game of blackjack."""

def value_of_card(card):
    CARDS = ['J', 'Q', 'K']
    CARDS_NUM = ['2', '3', '4', '5','6', '7', '8', '9', '10']
    
    if card in CARDS:
        value = 10
    elif card is 'A':
        value = 1
    elif card in CARDS_NUM:
        value = int(card)
    else:
        pass
        
    return value

def higher_card(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)

    if value_one > value_two:
        return card_one
    elif value_two > value_one:
        return card_two
    else:
        return card_one, card_two
    


def value_of_ace(card_one, card_two):
    if card_one is 'A':
        value_one = 11
        value_two = value_of_card(card_two)
    elif card_two is 'A':
        value_one = value_of_card(card_one)
        value_two = 11
    else:
        value_one = value_of_card(card_one)
        value_two = value_of_card(card_two)

    if value_one + value_two > 10:
        return 1
    elif value_one + value_two <= 10:
        return 11

def is_blackjack(card_one, card_two):
    if card_one is 'A':
        value_one = 11
        value_two = value_of_card(card_two)
    elif card_two is 'A':
        value_one = value_of_card(card_one)
        value_two = 11
    else:
        value_one = value_of_card(card_one)
        value_two = value_of_card(card_two)

    if value_one + value_two == 21:
        return True
    elif value_one + value_two != 21:
        return False

def can_split_pairs(card_one, card_two):
    if card_one is 'A' and card_two is 'A':
        return True
    elif card_one is 'A':
        value_one = 11
        value_two = value_of_card(card_two)
    elif card_two is 'A':
        value_one = value_of_card(card_one)
        value_two = 11
    else:
        value_one = value_of_card(card_one)
        value_two = value_of_card(card_two)

    if value_one == value_two:
        return True
    elif value_one != value_two:
        return False

def can_double_down(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    VALUES = [9,10,11]
    
    if value_one + value_two in VALUES:
        return True
    else:
        return False