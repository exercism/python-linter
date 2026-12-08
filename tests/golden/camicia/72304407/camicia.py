from collections import deque

PENALTIES = {
    "J": 1,
    "Q": 2,
    "K": 3,
    "A": 4,
}


def simulate_game(player_a, player_b):
    player_a = deque(player_a.split() if isinstance(player_a, str) else player_a)
    player_b = deque(player_b.split() if isinstance(player_b, str) else player_b)

    pile = []
    cards = 0
    tricks = 0
    current_player = 0
    penalty = 0
    last_payment_player = None
    seen_states = set()

    def normalize(deck):
        return tuple("N" if card not in PENALTIES else card for card in deck)

    while True:
        if penalty == 0 and not pile:
            state = (
                normalize(player_a),
                normalize(player_b),
                current_player,
            )
            if state in seen_states:
                return {
                    "status": "loop",
                    "cards": cards,
                    "tricks": tricks,
                }
            seen_states.add(state)

        decks = [player_a, player_b]
        opponent = 1 - current_player

        if not decks[current_player]:
            winner = opponent
            if pile:
                decks[winner].extend(pile)
                pile.clear()
                tricks += 1

                if len(decks[winner]) == len(player_a) + len(player_b):
                    return {
                        "status": "finished",
                        "cards": cards,
                        "tricks": tricks,
                    }

            current_player = winner
            penalty = 0
            last_payment_player = None
            continue

        card = decks[current_player].popleft()
        pile.append(card)
        cards += 1

        if card in PENALTIES:
            penalty = PENALTIES[card]
            last_payment_player = current_player
            current_player = opponent
        elif penalty > 0:
            penalty -= 1

            if penalty == 0:
                winner = last_payment_player
                decks[winner].extend(pile)
                pile.clear()
                tricks += 1

                if len(decks[winner]) == len(player_a) + len(player_b):
                    return {
                        "status": "finished",
                        "cards": cards,
                        "tricks": tricks,
                    }

                current_player = winner
                last_payment_player = None
        else:
            current_player = opponent