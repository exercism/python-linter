"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card: str):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.
    """
    face_cards = {'J', 'Q', 'K'}
    ace_card = 'A'
    shit_cards: dict[str, int] = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10
    }

    if(face_cards.__contains__(card)):
        return 10
    if(ace_card.__eq__(card)):
        return 1
    if(card in shit_cards):
        return shit_cards[card]
    raise ValueError("something went wrong!")


def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)

    if value_one > value_two:
        return card_one
    if value_one < value_two:
        return card_two
    cards: tuple[str, str] = (card_one, card_two)
    return cards


def value_of_ace(card_one, card_two):
    card_values = {
        "J": 10,
        "Q": 10,
        "K": 10,
        "A": 11
    }

    def get_value(card):
        return card_values.get(card, int(card) if card.isdigit() else 0)

    total = get_value(card_one) + get_value(card_two)

    return 11 if total + 11 <= 21 else 1


def is_blackjack(card_one, card_two):
    return "A" in (card_one, card_two) and (
        value_of_card(card_one) + value_of_card(card_two) == 11
    )

def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """
    return value_of_card(card_one) == value_of_card(card_two)

def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    value = value_one + value_two
    totals: list = (9, 10, 11)

    if(totals.__contains__(value)):
        return True
    return False
