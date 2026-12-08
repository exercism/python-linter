
from collections import deque


def simulate_game(player_a, player_b):
    decks = [deque(player_a), deque(player_b)]
    pile = []
    turn = 0
    cards = 0
    tricks = 0
    penalty = 0
    claimant = None
    seen = set()

    def normalize(deck):
        return tuple(
            "N" if card not in ("J", "Q", "K", "A") else card
            for card in deck
        )

    while True:
        # Check for a repeated deck configuration at round start
        if not pile and penalty == 0:
            state = (
                normalize(decks[0]),
                normalize(decks[1]),
                turn
            )

            if state in seen:
                return {
                    "status": "loop",
                    "cards": cards,
                    "tricks": tricks
                }

            seen.add(state)

        # The current player cannot play
        if not decks[turn]:
            winner = 1 - turn
            decks[winner].extend(pile)
            pile.clear()
            tricks += 1

            if len(decks[winner]) == len(player_a) + len(player_b):
                return {
                    "status": "finished",
                    "cards": cards,
                    "tricks": tricks
                }

            turn = winner
            penalty = 0
            claimant = None
            continue

        # Play the top card
        card = decks[turn].popleft()
        pile.append(card)
        cards += 1

        if card in ("J", "Q", "K", "A"):
            # A payment card interrupts any existing penalty
            values = {"J": 1, "Q": 2, "K": 3, "A": 4}
            penalty = values[card]
            claimant = turn
            turn = 1 - turn

        elif penalty > 0:
            # The same player continues paying the penalty
            penalty -= 1

            if penalty == 0:
                winner = claimant
                decks[winner].extend(pile)
                pile.clear()
                tricks += 1

                if len(decks[winner]) == len(player_a) + len(player_b):
                    return {
                        "status": "finished",
                        "cards": cards,
                        "tricks": tricks
                    }

                turn = winner
                claimant = None
            # Otherwise, turn stays with the player paying

        else:
            # Normal card: pass play to the other player
            turn = 1 - turn
