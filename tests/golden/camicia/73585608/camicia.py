from collections import deque

PENALTIES = {"J": 1, "Q": 2, "K": 3, "A": 4}
TOTAL_CARDS = None


def _mask_card(card):
    return card if card in PENALTIES else "X"


def _state_key(deck_a, deck_b, pile, turn, penalty_remaining, last_payer):
    return (
        tuple(_mask_card(c) for c in deck_a),
        tuple(_mask_card(c) for c in deck_b),
        tuple(_mask_card(c) for c in pile),
        turn,
        penalty_remaining,
        last_payer,
    )


def _other(player):
    return "B" if player == "A" else "A"


def simulate_game(player_a, player_b):
    deck_a = deque(player_a)
    deck_b = deque(player_b)
    pile = deque()

    total_cards = len(deck_a) + len(deck_b)
    cards_played = 0
    tricks = 0

    turn = "A"
    penalty_remaining = 0
    last_payer = None
    visited = set()

    def deck_for(player):
        return deck_a if player == "A" else deck_b

    def collect_pile(winner):
        nonlocal tricks, turn, penalty_remaining, last_payer
        tricks += 1
        winner_deck = deck_for(winner)
        while pile:
            winner_deck.append(pile.popleft())
        penalty_remaining = 0
        last_payer = None
        turn = winner

    while True:
        key = _state_key(deck_a, deck_b, pile, turn, penalty_remaining, last_payer)
        if key in visited:
            return {"status": "loop", "cards": cards_played, "tricks": tricks}
        visited.add(key)

        current_deck = deck_for(turn)

        if not current_deck:
            if not pile:
                return {"status": "finished", "cards": cards_played, "tricks": tricks}
            winner = _other(turn) if penalty_remaining > 0 or last_payer is None else last_payer
            collect_pile(winner)
            if len(deck_for(winner)) == total_cards:
                return {"status": "finished", "cards": cards_played, "tricks": tricks}
            continue

        card = current_deck.popleft()
        pile.append(card)
        cards_played += 1

        if card in PENALTIES:
            penalty_remaining = PENALTIES[card]
            last_payer = turn
            turn = _other(turn)
        else:
            if penalty_remaining > 0:
                penalty_remaining -= 1
                if penalty_remaining == 0:
                    winner = last_payer
                    collect_pile(winner)
                    if len(deck_for(winner)) == total_cards:
                        return {"status": "finished", "cards": cards_played, "tricks": tricks}
            else:
                turn = _other(turn)