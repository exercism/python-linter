def simulate_game(deck_a: list[str], deck_b: list[str]) -> dict:
    # Payment penalties mapping
    PENALTIES = {'J': 1, 'Q': 2, 'K': 3, 'A': 4}
    
    def normalize_card(card: str) -> str:
        """Replace number cards with 'N' for state hashing."""
        return card if card in PENALTIES else 'N'

    def get_state(p_a, p_b, pile, turn, penalty, active_player):
        """Construct a hashable unique state representation."""
        return (
            tuple(normalize_card(c) for c in p_a),
            tuple(normalize_card(c) for c in p_b),
            tuple(normalize_card(c) for c in pile),
            turn,
            penalty,
            active_player
        )

    # Copy decks to preserve originals
    p_a = list(deck_a)
    p_b = list(deck_b)
    pile = []
    
    visited_states = set()
    total_cards_played = 0
    tricks = 0
    
    current_turn = 'A'      # 'A' or 'B'
    penalty_due = 0
    last_payment_player = None

    while True:
        # Check for loop at the start of a round (when no penalty is in progress and pile is empty)
        if penalty_due == 0 and len(pile) == 0:
            state = get_state(p_a, p_b, pile, current_turn, penalty_due, last_payment_player)
            if state in visited_states:
                return {
                    "status": "loop",
                    "cards": total_cards_played,
                    "tricks": tricks
                }
            visited_states.add(state)

        # Active player check
        active_deck = p_a if current_turn == 'A' else p_b
        opponent_turn = 'B' if current_turn == 'A' else 'A'

        # If current player has no cards left, opponent wins the trick & remaining cards
        if not active_deck:
            winner_deck = p_b if current_turn == 'A' else p_a
            winner_deck.extend(pile)
            pile = []
            tricks += 1
            
            # Check game end
            if len(p_a) == 0 or len(p_b) == 0:
                return {
                    "status": "finished",
                    "cards": total_cards_played,
                    "tricks": tricks
                }
            
            # Reset round after trick
            current_turn = last_payment_player if last_payment_player else opponent_turn
            penalty_due = 0
            last_payment_player = None
            continue

        # Play a card
        card = active_deck.pop(0)
        pile.append(card)
        total_cards_played += 1

        if card in PENALTIES:
            # Payment card played
            penalty_due = PENALTIES[card]
            last_payment_player = current_turn
            current_turn = opponent_turn
        elif penalty_due > 0:
            # Paying off a penalty with a non-payment card
            penalty_due -= 1
            if penalty_due == 0:
                # Penalty completed successfully! Last payment player collects the pile.
                winner_deck = p_a if last_payment_player == 'A' else p_b
                winner_deck.extend(pile)
                pile = []
                tricks += 1
                
                # Check game end condition
                if len(p_a) == 0 or len(p_b) == 0:
                    return {
                        "status": "finished",
                        "cards": total_cards_played,
                        "tricks": tricks
                    }
                
                # Winner starts next round
                current_turn = last_payment_player
                last_payment_player = None
        else:
            # Normal turn with non-payment card
            current_turn = opponent_turn