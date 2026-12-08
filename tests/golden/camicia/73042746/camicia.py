from collections import deque

PAYMENT_VALUES = {"J": 1, "Q": 2, "K": 3, "A": 4}


def simulate_game(player_a, player_b):
    decks = [deque(player_a), deque(player_b)]
    pile = []
    turn = 0  # 0 for player_a, 1 for player_b
    penalty = 0
    collector = None

    cards_played = 0
    tricks = 0
    seen_states = set()

    def normalize(deck):
        return tuple(card if card in PAYMENT_VALUES else "N" for card in deck)

    while True:
        # Record state at the start of each round (when the central pile is empty)
        if not pile:
            state = (normalize(decks[0]), normalize(decks[1]), turn)
            if state in seen_states:
                return {"status": "loop", "tricks": tricks, "cards": cards_played}
            seen_states.add(state)

        # If the current player has no cards left to play, the other player wins the pile
        if not decks[turn]:
            if pile:
                winner = 1 - turn
                decks[winner].extend(pile)
                pile.clear()
                tricks += 1
            return {"status": "finished", "tricks": tricks, "cards": cards_played}

        # Play top card onto the central pile
        card = decks[turn].popleft()
        pile.append(card)
        cards_played += 1

        if card in PAYMENT_VALUES:
            # New payment card interrupts any active penalty and switches turns
            penalty = PAYMENT_VALUES[card]
            collector = turn
            turn = 1 - turn
        elif penalty > 0:
            # Number card played while paying off a penalty
            penalty -= 1
            if penalty == 0:
                decks[collector].extend(pile)
                pile.clear()
                tricks += 1
                turn = collector
                collector = None
                # Stop immediately if a player has collected all the cards
                if not decks[0] or not decks[1]:
                    return {"status": "finished", "tricks": tricks, "cards": cards_played}
        else:
            # Normal play with no active penalty
            turn = 1 - turn
