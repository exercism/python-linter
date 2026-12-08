"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    card = str(card)

    if card in ("J","Q","K"):
        return 10 

    if card == "A":
        return 1 

    if card in ("2","3","4","5","6","7","8","9","10"):
        return int(card)

    
def higher_card(card_one, card_two):

    if card_one in ("1","2","3","4","5","6","7","8","9","10"):
        card_one = int(card_one)
    if card_two in ("1","2","3","4","5","6","7","8","9","10"):
        card_two = int(card_two)

    card_one_str = str(card_one)
    card_two_str = str(card_two)

    if card_one == "K" or card_one == "Q" or card_one == "J":
        card_one = 10
    if card_two == "K" or card_two == "Q" or card_two == "J":
        card_two = 10

    if card_one == "A":
        card_one = 1 
    if card_two == "A":
        card_two = 1 

    if card_one > card_two:
        return card_one_str
    if card_one < card_two:
        return card_two_str
    if card_one == card_two:
        return card_one_str,card_two_str

    
def value_of_ace(card_one, card_two):
    original_card_one = card_one
    original_card_two = card_two
    
    if card_one in ("2","3","4","5","6","7","8","9","10"):
        card_one = int(card_one)
    if card_two in ("2","3","4","5","6","7","8","9","10"):
        card_two = int(card_two)

    if card_one in ("K", "J","Q"):
        card_one = 10 
    if card_two in ("K","J","Q"):
        card_two = 10 

    if card_one == "A":
        card_one = 11 
    if card_two == "A":
        card_two = 11 

    result = card_one + card_two

    if original_card_one == "A":
        return 1 
    elif original_card_two == "A":
        return 1

    if result + 11 <= 21:
        return 11
    else:
        return 1


def is_blackjack(card_one, card_two):
    
    values = {
        "K": 10,
        "Q": 10,
        "J": 10,
        "A": 11, 
    }

    if card_one in values:
        card_one = values[card_one]
    if card_two in values:
        card_two = values[card_two]

    if card_one in ("2","3","4","5","6","7","8","9","10"):
        card_one = int(card_one)
    if card_two in ("2","3","4","5","6","7","8","9","10"):
        card_two = int(card_one)

    if card_one == 11 and card_two == 10 or card_one == 10 and card_two == 11:
        return True 
    else: 
        return False 

def can_split_pairs(card_one, card_two):

    card_values = {
        "K": 10,
        "Q": 10,
        "J": 10,
        "A": 11
    }

    if card_one in card_values:
        card_one = card_values[card_one]
    if card_two in card_values:
        card_two = card_values[card_two]

    if card_one in ("2","3","4","5","6","7","8","9","10"):
        card_one = int(card_one)
    if card_two in ("2","3","4","5","6","7","8","9","10"):
        card_two = int(card_two)

    if card_one == card_two:
        return True 
    else:
        return False


def can_double_down(card_one, card_two):

    card_values = {
        "K": 10,
        "Q": 10,
        "J": 10,
        "A": 1
    }

    if card_one in card_values:
        card_one = card_values[card_one]
    if card_two in card_values:
        card_two = card_values[card_two]

    if card_one in ("2","3","4","5","6","7","8","9","10"):
        card_one = int(card_one)
    if card_two in ("2","3","4","5","6","7","8","9","10"):
        card_two = int(card_two)

    result = card_one + card_two

    if result >= 9 and result <= 11:
        return True 
    else:
        return False 