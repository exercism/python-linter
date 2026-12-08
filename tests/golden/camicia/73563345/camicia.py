from collections import deque

PENALTIES = {"J": 1, "Q": 2, "K": 3, "A": 4}


def simulate_game(player_a, player_b):
    hands = [deque(player_a), deque(player_b)]
    turn = 0  # 0 = Player A, 1 = Player B
    seen_states = set()
    cards_played = 0
    tricks = 0

    def state_signature(current_turn):
        # Number cards are interchangeable for loop detection
        norm_a = tuple(c if c in PENALTIES else "N" for c in hands[0])
        norm_b = tuple(c if c in PENALTIES else "N" for c in hands[1])
        return (current_turn, norm_a, norm_b)

    while hands[0] and hands[1]:
        sig = state_signature(turn)
        if sig in seen_states:
            return {"status": "loop", "cards": cards_played, "tricks": tricks}
        seen_states.add(sig)

        pile = []
        penalty = 0
        last_payer = None

        while True:
            # Current player tries to play a card
            if not hands[turn]:
                # Current player ran out of cards; opponent collects the pile
                winner = 1 - turn
                hands[winner].extend(pile)
                tricks += 1
                turn = winner
                break

            card = hands[turn].popleft()
            pile.append(card)
            cards_played += 1

            if card in PENALTIES:
                # Payment card played: opponent must pay the new penalty
                penalty = PENALTIES[card]
                last_payer = turn
                turn = 1 - turn
            elif penalty > 0:
                # Number card played while paying a penalty
                penalty -= 1
                if penalty == 0:
                    # Penalty paid in full without interruption
                    hands[last_payer].extend(pile)
                    tricks += 1
                    turn = last_payer
                    break
            else:
                # Normal number card with no active penalty: pass turn
                turn = 1 - turn

    return {"status": "finished", "cards": cards_played, "tricks": tricks}
