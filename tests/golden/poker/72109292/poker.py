class Card:
    # enum-like

    def __init__(self, text):
        self.text = text
        # 'C', 'S', 'D', or 'H' with no ordering
        self.color = self.check_color(text[-1])
        self.rank = self.rank_code(text[:-1])

    def check_color(self, text):
        if text in ('C', 'H', 'D', 'S'):
            return text
        else:
            raise ValueError

    def rank_code(self, text):
        if text == 'A':
            return 14
        if text == 'J':
            return 11
        if text == 'Q':
            return 12
        if text == 'K':
            return 13
        try:
            value = int(text)
        except BaseException:
            raise ValueError
        if not 1 <= value <= 10:
            raise ValueError
        return value

    def __eq__(self, other):
        return self.rank == other.rank

    def __gt__(self, other):
        return self.rank > other.rank


class Card_Alt(Card):  # alternative where Ace = 1

    def rank_code(self, text):
        if text == 'A':
            return 1
        return super().rank_code(text)


# enum-like codes for categories
(FIVE, ROYAL_FLUSH, STRAIGHT_FLUSH, FOUR, FULL_HOUSE, FLUSH,
 STRAIGHT, THREE, DOUBLE_PAIR, PAIR, NOTHING) = range(11)


class Hand:

    def __init__(self, text):
        self.text = text
        self.tiebreaker1 = None
        self.tiebreaker2 = None
        self.cards = [Card(word) for word in text.split()]
        self.cards.sort()
        self.category1 = self.categorize(self.cards)
        # do an alternative analysis where Ace =  1, and accept the higher
        # result
        self.cards_alt = [Card_Alt(word) for word in text.split()]
        self.cards_alt.sort()
        self.category2 = self.categorize(self.cards_alt)
        self.category = min(self.category1, self.category2)
        # interpret Aces as highest for tiebreakers
        if self.tiebreaker1 == 1:
            self.tiebreaker1 = 14
        if self.tiebreaker2 == 1:
            self.tiebreaker2 = 14

    def categorize(self, cards):
        diffs = [card2.rank - card1.rank for card1,
                 card2 in zip(cards[:-1], cards[1:])]
        ranks = [card.rank for card in cards]
        counts = {rank: ranks.count(rank) for rank in set(ranks)}
        if 5 in counts.values():
            # not possible without joker or multiple decks
            self.tiebreaker1 = [rank for rank,
                                value in counts.items() if value == 5]
            return FIVE
        if (all([card.color == cards[0].color for card in cards])
                and [card.rank for card in cards] == [10, 11, 12, 13, 14]):
            self.tiebreaker1 = max(cards).rank
            return ROYAL_FLUSH
        if (all([card.color == cards[0].color for card in cards])
                and all([d == 1 for d in diffs])):
            self.tiebreaker1 = max(cards).rank
            return STRAIGHT_FLUSH
        if 4 in counts.values():
            self.tiebreaker1 = [rank for rank,
                                value in counts.items() if value == 4][0]
            self.tiebreaker2 = [rank for rank,
                                value in counts.items() if value == 1][0]
            return FOUR
        if 3 in counts.values() and 2 in counts.values():
            self.tiebreaker1 = [rank for rank,
                                value in counts.items() if value == 3][0]
            self.tiebreaker2 = [rank for rank,
                                value in counts.items() if value == 2][0]
            return FULL_HOUSE
        if all([card.color == cards[0].color for card in cards]):
            self.tiebreaker1 = max(cards).rank
            return FLUSH
        if all([d == 1 for d in diffs]):
            self.tiebreaker1 = max(cards).rank
            return STRAIGHT
        if 3 in counts.values():
            self.tiebreaker1 = [rank for rank,
                                value in counts.items() if value == 3][0]
            self.tiebreaker2 = max(
                [rank for rank, value in counts.items() if value == 1])
            print(self.tiebreaker1, self.tiebreaker2)
            return THREE
        if sum([d == 0 for d in diffs]) == 2:
            self.tiebreaker1 = max(
                [rank for rank, value in counts.items() if value == 2])
            self.tiebreaker2 = min(
                [rank for rank, value in counts.items() if value == 2])
            return DOUBLE_PAIR
        if 0 in diffs:
            self.tiebreaker1 = [rank for rank,
                                value in counts.items() if value == 2][0]
            self.tiebreaker2 = max(
                [rank for rank, value in counts.items() if value == 1])
            return PAIR
        self.tiebreaker1 = max(cards).rank
        return NOTHING

    def __gt__(self, other):
        if self.category == other.category:
            return (self.tiebreaker1, self.tiebreaker2) > (
                other.tiebreaker1, other.tiebreaker2)
        return self.category < other.category

    def __eq__(self, other):
        return all([a == b for a, b in zip(self.cards, other.cards)]
                   ) and self.tiebreaker1 == other.tiebreaker1 and self.tiebreaker2 == other.tiebreaker2


def best_hands(hands_text):
    hands = [Hand(text) for text in hands_text]
    best = [hands[0]]
    for hand in hands[1:]:
        if hand > best[0]:
            best = [hand]
        elif hand == best[0]:
            best.append(hand)
    return [hand.text for hand in best]
