def value_of_card(card):
    if card in {"2", "3", "4", "5", "6", "7", "8", "9", "10"}:
        card_number=int(card)
        return card_number
    elif card=='K' or card=='Q' or card=='J':
        return 10
    elif card=='A':
        return 1
def higher_card(card_one, card_two):
    if card_one in {'J','K','Q'}:
        value_one=10
    elif card_one=='A':
        value_one=1
    elif card_one in {'2','3','4','5','6','7','8','9','10'}:
        value_one=int(card_one)
    if card_two in {'J','K','Q'}:
        value_two=10
    elif card_two=='A':
        value_two=1
    elif card_two in {'2','3','4','5','6','7','8','9','10'}:
        value_two=int(card_two)
    if value_one>value_two:
        return card_one
    elif value_two>value_one:
        return card_two
    elif value_one==value_two:
        return  card_one, card_two
def value_of_ace(card_one, card_two):
    if card_one=='A' or card_two=='A':
        ace_value=1
        return ace_value
    else:
        if card_one in {'J','K','Q'}:
             value_one=10
        elif card_one in {'2','3','4','5','6','7','8','9','10'}:
             value_one=int(card_one)
        if card_two in {'J','K','Q'}:
            value_two=10
        elif card_two in {'2','3','4','5','6','7','8','9','10'}:
             value_two=int(card_two)
        value_sum=value_one+value_two
        if value_sum<11:
            ace_value=11
        else:
            ace_value=1
        return ace_value       
def is_blackjack(card_one, card_two):
    if card_one=='A' or card_two=='A':
        if card_one=='J' or card_two=='J' or card_one=='Q' or card_two=='Q' or card_one=='K' or card_two=='K' or card_one=='10' or card_two=='10':
            return True
        else:
            return False
    else:
        return False
def can_split_pairs(card_one, card_two):
    if card_one==card_two or (card_one in {'K','Q','J'} and card_two in {'K','Q','J'}):
        return True
    else:
        return False
def can_double_down(card_one, card_two):
    if card_one in {'J','K','Q'}:
        value_one=10
    elif card_one in {'2','3','4','5','6','7','8','9','10'}:
        value_one=int(card_one)
    elif card_one=='A':
        value_one=1
    if card_two in {'J','K','Q'}:
        value_two=10
    elif card_two in {'2','3','4','5','6','7','8','9','10'}:
        value_two=int(card_two)
    elif card_two=='A':
        value_two=1   
    value_sum=value_one+value_two
    if value_sum==9 or value_sum==10 or value_sum==11:
        return True
    else:
        return False


        
               