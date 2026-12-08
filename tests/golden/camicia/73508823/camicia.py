from collections import deque


def simulate_game(player_a, player_b):
    decks = [deque(player_a), deque(player_b)]

    penalty_values = {
        "J": 1,
        "Q": 2,
        "K": 3,
        "A": 4
    }

    total_cards = len(player_a) + len(player_b)

    pile = []
    cards = 0
    tricks = 0

    turn = 0
    penalty = 0
    collector = None

    seen_states = set()

    def normalize(deck):
        return tuple(
            card if card in penalty_values else "N"
            for card in deck
        )

    while True:

        # Detect repeated deck configurations
        if penalty == 0 and not pile:
            state = (
                turn,
                normalize(decks[0]),
                normalize(decks[1])
            )

            if state in seen_states:
                return {
                    "status": "loop",
                    "cards": cards,
                    "tricks": tricks
                }

            seen_states.add(state)

        # Player runs out of cards
        if not decks[turn]:
            winner = 1 - turn

            decks[winner].extend(pile)
            pile.clear()

            tricks += 1
            penalty = 0

            if len(decks[winner]) == total_cards:
                return {
                    "status": "finished",
                    "cards": cards,
                    "tricks": tricks
                }

            turn = winner
            continue

        # Play the top card
        card = decks[turn].popleft()
        pile.append(card)
        cards += 1

        # Payment card
        if card in penalty_values:
            penalty = penalty_values[card]
            collector = turn
            turn = 1 - turn

        # Number card during penalty
        elif penalty > 0:
            penalty -= 1

            if penalty == 0:
                winner = collector

                decks[winner].extend(pile)
                pile.clear()

                tricks += 1

                if len(decks[winner]) == total_cards:
                    return {
                        "status": "finished",
                        "cards": cards,
                        "tricks": tricks
                    }

                turn = winner

        # Normal number card
        else:
            turn = 1 - turn
            