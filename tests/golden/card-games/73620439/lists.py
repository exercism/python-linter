
def get_rounds(number):

    return [number, number + 1, number + 2]

def concatenate_rounds(rounds_1, rounds_2):

    return rounds_1 + rounds_2

def list_contains_round(rounds, number):

    for num in rounds:
        if num == number:
            return True
    return False

def card_average(hand):

    return sum(hand) / len(hand)

def approx_average_is_average(hand):

    alt1 = (min(hand) + max(hand)) / 2
    alt2 = hand[len(hand) // 2]
    if card_average(hand) == alt1 or card_average(hand) == alt2:
        return True
    return False

def average_even_is_average_odd(hand):

    if card_average(hand[::2]) == card_average(hand[1::2]):
        return True
    return False

def maybe_double_last(hand):

    if hand[-1] == 11:
        hand[-1] = 22
    return hand