
from collections import deque


def simulate_game(player_a, player_b):
    # Convert the input decks into queues
    if isinstance(player_a, str):
        player_a = player_a.split() if " " in player_a else list(player_a)

    if isinstance(player_b, str):
        player_b = player_b.split() if " " in player_b else list(player_b)

    decks = [
        deque(player_a),
        deque(player_b)
    ]

    total_cards = len(player_a) + len(player_b)

    pile = []
    cards_played = 0
    tricks = 0

    turn = 0
    penalty = 0
    collector = None

    seen_states = set()

    payment_values = {
        "J": 1,
        "Q": 2,
        "K": 3,
        "A": 4
    }

    def get_state():
        # Ignore number-card values, but preserve positions
        state = []

        for deck in decks:
            normalized = tuple(
                card if card in payment_values else "N"
                for card in deck
            )
            state.append(normalized)

        return tuple(state)

    def collect_pile(winner):
        nonlocal pile, tricks

        decks[winner].extend(pile)
        pile = []
        tricks += 1

    while True:

        # Check for a repeated state at the beginning of a round
        if not pile and penalty == 0:
            state = get_state()

            if state in seen_states:
                return {
                    "status": "loop",
                    "cards": cards_played,
                    "tricks": tricks
                }

            seen_states.add(state)

        # Check whether the current player has cards
        if not decks[turn]:
            winner = 1 - turn

            collect_pile(winner)

            if len(decks[winner]) == total_cards:
                return {
                    "status": "finished",
                    "cards": cards_played,
                    "tricks": tricks
                }

            turn = winner
            penalty = 0
            collector = None
            continue

        # Play the top card
        card = decks[turn].popleft()
        pile.append(card)
        cards_played += 1

        # Payment card
        if card in payment_values:
            penalty = payment_values[card]
            collector = turn
            turn = 1 - turn

        # Normal card while paying a penalty
        elif penalty > 0:
            penalty -= 1

            if penalty == 0:
                winner = collector

                collect_pile(winner)

                if len(decks[winner]) == total_cards:
                    return {
                        "status": "finished",
                        "cards": cards_played,
                        "tricks": tricks
                    }

                turn = winner
                collector = None

        # Normal card during ordinary play
        else:
            turn = 1 - turn
