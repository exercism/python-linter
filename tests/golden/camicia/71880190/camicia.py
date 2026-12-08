"""A merry camicia game module."""


from __future__ import annotations
from typing import Any


PENALTY = {
    "J": 1,
    "Q": 2,
    "K": 3,
    "A": 4,
}

NUMERIC_CARD_STUB = "x"

FINISHED = "finished"
LOOP = "loop"


class GameState:
    """Camicia game state class."""

    def __init__(self, hand_a: list[str], hand_b: list[str]):
        self.hand_a = list(hand_a)
        self.hand_b = list(hand_b)
        self.pile = []

        self.turn  = 0
        self.penalty = 0
        self.cards = 0
        self.tricks = 0

    @property
    def hand(self):
        """Return current hand."""
        return (self.hand_a, self.hand_b)[self.turn]

    @property
    def next_hand_is_empty(self) -> bool:
        """Peek to see if next hand is empty."""
        next_turn_index = (self.turn + 1) % 2
        hands = (self.hand_a, self.hand_b)
        hand = hands[next_turn_index]
        return bool(len(hand) == 0)

    def next_player(self) -> int:
        """Next turn."""
        self.turn = (self.turn + 1) % 2
        return self.turn

    def play_card(self) -> str:
        """Play card from current hand."""
        card = self.hand.pop(0)
        self.pile.append(card)
        self.cards += 1
        return card

    def apply_penalty(self, card: str) -> None:
        """Apply penalty to current player based on card value."""
        self.penalty = PENALTY[card]

    def end_of_penalty(self) -> bool:
        """Suffer penalty and return if done."""
        if self.penalty == 0:
            return False

        self.penalty -= 1

        return self.penalty == 0

    def take_pile(self) -> None:
        """Take pile into current hand."""
        self.hand.extend(self.pile)
        self.pile = []
        self.tricks += 1

    def summary(self, status: str) -> dict[str, Any]:
        """Summarize game."""
        return {
            "status": status,
            "cards": self.cards,
            "tricks": self.tricks,
        }

    def take_snapshot(self) -> str:
        """Take game snapshot considering player hands."""
        return game_snapshot(self.hand_a, self.hand_b, self.turn)

    def snapshot_seen_before(self, snapshots: set[str]) -> bool:
        """Return if snapshot seen and keep track of snapshots."""
        snapshot = self.take_snapshot()
        seen = snapshot in snapshots
        snapshots.add(snapshot)
        return seen

    def __str__(self):
        print("Player 1", self.hand_a)
        print("Player 2", self.hand_b)
        print("Pile", self.pile)
        print("penalty", self.penalty)
        print("\n")


def simulate_game(player_a: list[str], player_b: list[str]) -> dict[str, Any]:
    """Simulate a camicia game."""

    state = GameState(player_a, player_b)
    snapshots = {state.take_snapshot()}

    while True:
        hand = state.hand

        if not hand:
            state.next_player()
            state.take_pile()
            break

        card = state.play_card()

        if not is_number_card(card):
            state.next_player()
            state.apply_penalty(card)
            continue

        if state.end_of_penalty():
            state.next_player()
            state.take_pile()

            if state.next_hand_is_empty:
                break

            if state.snapshot_seen_before(snapshots):
                return state.summary(LOOP)

            continue

        if not state.penalty:
            state.next_player()

    return state.summary(FINISHED)


def game_snapshot(hand_a: list[str], hand_b: list[str], turn: int) -> str:
    """Return game snapshot tuple for given hands."""
    return f"{flatten_hand(hand_a)}|{flatten_hand(hand_b)}|{turn}"


def flatten_hand(hand: list[str]) -> str:
    """Convert hand to significant string."""
    return "".join(
        NUMERIC_CARD_STUB if is_number_card(card) else card
        for card in hand
    )


def is_number_card(card: str) -> bool:
    """Check whether the card is numeric."""
    return card.isdigit()