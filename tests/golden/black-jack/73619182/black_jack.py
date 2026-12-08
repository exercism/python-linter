
"""Functions to help play and score a game of blackjack."""

def value_of_card(card):
    """Determine the scoring value of a card."""
    if card in ['J', 'Q', 'K']:
        return 10
    elif card == 'A':
        return 1
    else:
        return int(card)

def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand."""
    val_one = value_of_card(card_one)
    val_two = value_of_card(card_two)
    
    if val_one > val_two:
        return card_one
    elif val_two > val_one:
        return card_two
    else:
        return card_one, card_two

def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card."""
    if card_one == 'A' or card_two == 'A':
        return 1
        
    # 获取两张牌的数值并相加
    current_sum = value_of_card(card_one) + value_of_card(card_two)
    
    if current_sum + 11 > 21:
        return 1
    else:
        return 11

def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'."""
    ten_cards = ['10', 'J', 'Q', 'K']
    
    if (card_one == 'A' and card_two in ten_cards) or \
       (card_two == 'A' and card_one in ten_cards):
        return True
    return False

def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands."""
    if value_of_card(card_one) == value_of_card(card_two):
        return True
    else:
        return False

def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet."""
    total = value_of_card(card_one) + value_of_card(card_two)
    return total in [9, 10, 11]