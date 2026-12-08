
"""Simulate the Camicia card game."""

from collections import deque


PENALTIES = {
    "J": 1,
    "Q": 2,
    "K": 3,
    "A": 4,
}


def card_signature(deck):
    """Return a deck signature, ignoring number card values."""

    return tuple(
        card if card in PENALTIES else "N"
        for card in deck
    )


def game_signature(player_a, player_b):
    """Return the game state for loop detection."""

    return (
        card_signature(player_a),
        card_signature(player_b),
    )


def collect_pile(winner, pile):
    """Add the central pile to the bottom of the winner's deck."""

    winner.extend(pile)
    pile.clear()


def simulate_game(player_a, player_b):
    """Simulate the Camicia game."""

    players = [
        deque(player_a),
        deque(player_b),
    ]

    current_player = 0
    pile = []

    cards_played = 0
    tricks = 0

    previous_states = set()

    while True:
        player_a_deck, player_b_deck = players

        # Check whether the game has finished.
        if not player_a_deck or not player_b_deck:
            return {
                "status": "finished",
                "cards": cards_played,
                "tricks": tricks,
            }

        # Detect repeated deck configurations.
        state = game_signature(
            player_a_deck,
            player_b_deck,
        )

        if state in previous_states:
            return {
                "status": "loop",
                "cards": cards_played,
                "tricks": tricks,
            }

        previous_states.add(state)

        penalty = 0
        penalty_owner = None

        # Continue playing until the central pile is collected.
        while True:
            active_deck = players[current_player]

            # The current player cannot play a card.
            if not active_deck:
                winner = players[1 - current_player]
                collect_pile(winner, pile)

                tricks += 1
                current_player = 1 - current_player
                break

            # Play the top card.
            card = active_deck.popleft()
            pile.append(card)
            cards_played += 1

            if card in PENALTIES:
                # A new penalty card interrupts the previous penalty.
                penalty = PENALTIES[card]
                penalty_owner = current_player

                # The opponent must pay the penalty.
                current_player = 1 - current_player

            elif penalty > 0:
                # Pay one card of the current penalty.
                penalty -= 1

                if penalty == 0:
                    # The player who played the last penalty card wins.
                    winner = players[penalty_owner]
                    collect_pile(winner, pile)

                    tricks += 1
                    current_player = penalty_owner
                    break

                # Otherwise, the same player continues paying.

            else:
                # An ordinary card passes the turn.
                current_player = 1 - current_player
