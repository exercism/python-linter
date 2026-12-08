
def value_of_card(card):

    if card == 'K' or card == 'Q' or card == 'J':
        res = 10
    if card == 'A':
        res = 1
    if card.isdigit():
        res = int(card)
    return res

def higher_card(card_one, card_two):

    if value_of_card(card_one) == value_of_card(card_two):
        return (card_one, card_two)
    if value_of_card(card_one) > value_of_card(card_two):
        return card_one
    if value_of_card(card_one) < value_of_card(card_two):
        return card_two

def value_of_ace(card_one, card_two):

    if 'A' in (card_one, card_two):
        return 1
    if value_of_card(card_one) + value_of_card(card_two) > 10:
        return 1
    return 11

def is_blackjack(card_one, card_two):

    if ('A' == card_one) and (value_of_card(card_two) == 10):
        return True
    if ('A' == card_two) and (value_of_card(card_one) == 10):
        return True
    return False

def can_split_pairs(card_one, card_two):

    if value_of_card(card_one) == value_of_card(card_two):
        return True
    return False

def can_double_down(card_one, card_two):

    if 9 <= value_of_card(card_one) + value_of_card(card_two) <= 11:
        return True
    return False
