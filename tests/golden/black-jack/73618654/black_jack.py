"""Functions to help play and score a game of blackjack."""


def value_of_card(card):
    """Determine the scoring value of a card (an ace counts as 1)."""
    if card in ('J', 'Q', 'K'):
        return 10
    if card == 'A':
        return 1
    return int(card)


def higher_card(card_one, card_two):
    """Determine which card has a higher value, or both if they are equal."""
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    if value_one == value_two:
        return card_one, card_two
    return card_one if value_one > value_two else card_two


def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value (1 or 11) for the next ace."""
    if 'A' in (card_one, card_two):
        return 1
    total = value_of_card(card_one) + value_of_card(card_two)
    return 11 if total + 11 <= 21 else 1


def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' blackjack (an ace and a ten-value card)."""
    return ('A' in (card_one, card_two)
            and 10 in (value_of_card(card_one), value_of_card(card_two)))


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands."""
    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet."""
    return 9 <= value_of_card(card_one) + value_of_card(card_two) <= 11
