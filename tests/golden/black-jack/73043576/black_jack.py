"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    if card in ['J', 'Q', 'K']:
        return 10
    elif card == 'A':
        return 1
    else:
        return int(card)


def higher_card(card_one, card_two):
    if card_one in ('J', 'Q', 'K'):
        value_one = 10
    elif card_one == 'A':
        value_one = 1
    else:
        value_one = int(card_one)

    if card_two in ('J', 'Q', 'K'):
        value_two = 10
    elif card_two == 'A':
        value_two = 1
    else:
        value_two = int(card_two)

    if value_one > value_two:
        return card_one
    if value_two > value_one:
        return card_two
    return card_one, card_two


def value_of_ace(card_one, card_two):
    if card_one in ('A') or card_two in ('A'):
       return 1
    if card_one in ('J', 'Q', 'K', '10'):
       value_one  = 10
    else: value_one = int(card_one)
    if card_two in ('J', 'Q', 'K', '10'):
       value_two = 10
    else: value_two = int(card_two)

    if value_one + value_two <= 10:
        return 11
    else: 
        return 1

def is_blackjack(card_one, card_two):
    if card_one in ('A') and card_two in ('J', 'Q', 'K', '10'):
        return True
    if card_two in ('A') and card_one in ('J', 'Q', 'K', '10'):
            return True
    return False

def can_split_pairs(card_one, card_two):
   if card_one == card_two:
      return True
   if card_one in ('J', 'Q', 'K') and card_two in ('J', 'Q', 'K'):
      return True
   return False





def can_double_down(card_one, card_two):
   if card_one in ('J', 'Q', 'K', '10'):
       value_one = 10
   if card_two in ('J', 'Q', 'K','10'):
       value_two = 10
   if card_one in ('A'):
       value_one = 1
   if card_two in ('A'):
       value_two = 1
   if card_one not in ('J', 'Q', 'K', '10', 'A'):
       value_one = int(card_one)
   if card_two not in ('J', 'Q', 'K', '10', 'A'):
       value_two = int(card_two)

   if value_one + value_two in (9,10,11):
      return True
   else:
      return False
