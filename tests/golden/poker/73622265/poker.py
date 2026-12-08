
from collections import Counter


def hand_rank(hand):
    cards = hand.split()

    values = {
        "2": 2, "3": 3, "4": 4, "5": 5,
        "6": 6, "7": 7, "8": 8, "9": 9,
        "10": 10, "J": 11, "Q": 12,
        "K": 13, "A": 14
    }

    ranks = sorted(
        [values[card[:-1]] for card in cards],
        reverse=True
    )

    suits = [card[-1] for card in cards]

    counts = Counter(ranks)
    groups = sorted(
        [(count, value) for value, count in counts.items()],
        reverse=True
    )

    is_flush = len(set(suits)) == 1

    unique_ranks = sorted(set(ranks))

    is_straight = len(unique_ranks) == 5 and (
        unique_ranks[-1] - unique_ranks[0] == 4
    )

    # Ace can also be low in A-2-3-4-5
    if unique_ranks == [2, 3, 4, 5, 14]:
        is_straight = True
        straight_high = 5
    else:
        straight_high = max(ranks)

    # Straight flush
    if is_straight and is_flush:
        return (8, straight_high)

    # Four of a kind
    if groups[0][0] == 4:
        return (7, groups[0][1], groups[1][1])

    # Full house
    if groups[0][0] == 3 and groups[1][0] == 2:
        return (6, groups[0][1], groups[1][1])

    # Flush
    if is_flush:
        return (5, *ranks)

    # Straight
    if is_straight:
        return (4, straight_high)

    # Three of a kind
    if groups[0][0] == 3:
        return (3, *[value for value in [g[1] for g in groups]])

    # Two pairs
    if groups[0][0] == 2 and groups[1][0] == 2:
        return (2, groups[0][1], groups[1][1], groups[2][1])

    # One pair
    if groups[0][0] == 2:
        return (1, *[g[1] for g in groups])

    # High card
    return (0, *ranks)


def best_hands(hands):
    if not hands:
        return []

    scores = [hand_rank(hand) for hand in hands]
    best_score = max(scores)

    return [
        hand for hand, score in zip(hands, scores)
        if score == best_score
    ]
