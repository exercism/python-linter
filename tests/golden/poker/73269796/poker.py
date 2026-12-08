from collections import Counter


CARD_VALUES = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14,
}


def _hand_rank(hand):
    values = [CARD_VALUES[card[:-1]] for card in hand.split()]
    counts = Counter(values)

    groups = sorted(
        ((count, value) for value, count in counts.items()),
        reverse=True,
    )
    values_descending = tuple(sorted(values, reverse=True))

    unique_values = sorted(counts)
    is_straight = len(unique_values) == 5

    if is_straight:
        if unique_values == [2, 3, 4, 5, 14]:
            straight_high = 5
        else:
            is_straight = unique_values[-1] - unique_values[0] == 4
            straight_high = unique_values[-1]

    suits = [card[-1] for card in hand.split()]
    is_flush = len(set(suits)) == 1

    if is_straight and is_flush:
        return (8, straight_high)

    if groups[0][0] == 4:
        four_value = groups[0][1]
        kicker = groups[1][1]
        return (7, four_value, kicker)

    if groups[0][0] == 3 and groups[1][0] == 2:
        three_value = groups[0][1]
        pair_value = groups[1][1]
        return (6, three_value, pair_value)

    if is_flush:
        return (5, *values_descending)

    if is_straight:
        return (4, straight_high)

    if groups[0][0] == 3:
        three_value = groups[0][1]
        kickers = tuple(sorted(
            (value for value in values if value != three_value),
            reverse=True,
        ))
        return (3, three_value, *kickers)

    if groups[0][0] == 2 and groups[1][0] == 2:
        pair_values = sorted(
            (value for count, value in groups if count == 2),
            reverse=True,
        )
        kicker = next(value for count, value in groups if count == 1)
        return (2, *pair_values, kicker)

    if groups[0][0] == 2:
        pair_value = groups[0][1]
        kickers = tuple(sorted(
            (value for value in values if value != pair_value),
            reverse=True,
        ))
        return (1, pair_value, *kickers)

    return (0, *values_descending)


def best_hands(hands):
    best_rank = max(_hand_rank(hand) for hand in hands)

    return [
        hand
        for hand in hands
        if _hand_rank(hand) == best_rank
    ]
