from collections import deque

PENALTY_CARDS = {
    "J": 1,
    "Q": 2,
    "K": 3,
    "A": 4,
}


def _normalize_card(card: str) -> str:
    return card if card in PENALTY_CARDS else "N"


def _state_signature(
    deck_a: deque[str],
    deck_b: deque[str],
    pile: list[str],
    turn: int,
    penalty_remaining: int,
    last_payer: int | None,
    round_start: bool,
) -> tuple:
    return (
        tuple(_normalize_card(c) for c in deck_a),
        tuple(_normalize_card(c) for c in deck_b),
        tuple(_normalize_card(c) for c in pile),
        turn,
        penalty_remaining,
        last_payer,
        round_start,
    )


def simulate_game(player_a: list[str], player_b: list[str]) -> dict[str, str | int]:
    decks = [deque(player_a), deque(player_b)]
    pile: list[str] = []
    seen: set[tuple] = set()

    turn = 0
    penalty_remaining = 0
    last_payer: int | None = None
    round_start = True

    cards_played = 0
    tricks = 0

    while True:
        if round_start and penalty_remaining == 0 and not pile:
            sig = _state_signature(
                decks[0], decks[1], pile, turn, penalty_remaining, last_payer, round_start
            )
            if sig in seen:
                return {
                    "status": "loop",
                    "cards": cards_played,
                    "tricks": tricks,
                }
            seen.add(sig)

        current = decks[turn]
        other = 1 - turn

        if not current:
            if pile:
                decks[other].extend(pile)
                pile.clear()
                tricks += 1
                if len(decks[other]) == cards_played - tricks * 0 + len(player_a) + len(player_b):
                    pass
                if len(decks[other]) == len(player_a) + len(player_b):
                    return {
                        "status": "finished",
                        "cards": cards_played,
                        "tricks": tricks,
                    }
            turn = other
            penalty_remaining = 0
            last_payer = None
            round_start = True
            continue

        card = current.popleft()
        pile.append(card)
        cards_played += 1

        if card in PENALTY_CARDS:
            penalty_remaining = PENALTY_CARDS[card]
            last_payer = turn
            turn = other
            round_start = False
        elif penalty_remaining > 0:
            penalty_remaining -= 1
            if penalty_remaining == 0:
                assert last_payer is not None
                decks[last_payer].extend(pile)
                pile.clear()
                tricks += 1
                if len(decks[last_payer]) == len(player_a) + len(player_b):
                    return {
                        "status": "finished",
                        "cards": cards_played,
                        "tricks": tricks,
                    }
                turn = last_payer
                last_payer = None
                round_start = True
            else:
                round_start = False
        else:
            turn = other
            round_start = False