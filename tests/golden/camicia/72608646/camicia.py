
from collections import deque

def simulate_game(player_a, player_b):
    players = [deque(player_a), deque(player_b)]

    penalty_values = {
        "J": 1,
        "Q": 2,
        "K": 3,
        "A": 4
    }

    total_cards = len(player_a) + len(player_b)
    pile = []
    cards_played = 0
    tricks = 0
    current = 0

    penalty_due = 0
    penalty_owner = None
    seen = set()
    round_start = True

    while True:
        # Check deck configuration at the start of each round.
        if round_start:
            state = (
                tuple("N" if c not in penalty_values else c
                      for c in players[0]),
                tuple("N" if c not in penalty_values else c
                      for c in players[1])
            )

            if state in seen:
                return {
                    "status": "loop",
                    "cards": cards_played,
                    "tricks": tricks
                }

            seen.add(state)
            round_start = False

        # If the current player has no cards, the other player wins the pile.
        if not players[current]:
            winner = 1 - current
            players[winner].extend(pile)
            pile.clear()
            tricks += 1

            if len(players[winner]) == total_cards:
                return {
                    "status": "finished",
                    "cards": cards_played,
                    "tricks": tricks
                }

            current = winner
            penalty_due = 0
            penalty_owner = None
            round_start = True
            continue

        # Play the top card.
        card = players[current].popleft()
        pile.append(card)
        cards_played += 1

        if penalty_due > 0:
            if card in penalty_values:
                # A new payment card interrupts the current penalty.
                penalty_due = penalty_values[card]
                penalty_owner = current
                current = 1 - current
            else:
                # The same player continues paying the penalty.
                penalty_due -= 1

                if penalty_due == 0:
                    winner = penalty_owner
                    players[winner].extend(pile)
                    pile.clear()
                    tricks += 1

                    if len(players[winner]) == total_cards:
                        return {
                            "status": "finished",
                            "cards": cards_played,
                            "tricks": tricks
                        }

                    current = winner
                    penalty_owner = None
                    round_start = True

        else:
            if card in penalty_values:
                penalty_due = penalty_values[card]
                penalty_owner = current
                current = 1 - current
            else:
                current = 1 - current
