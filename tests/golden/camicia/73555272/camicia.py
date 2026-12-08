
def simulate_game(player_a, player_b):
    player_a = list(player_a)
    player_b = list(player_b)

    payment_cards = {
        "J": 1,
        "Q": 2,
        "K": 3,
        "A": 4
    }

    cards_played = 0
    tricks = 0
    seen = set()

    # Player A starts the first round.
    current_player = 0

    def normalize(deck):
        return tuple(
            card if card in payment_cards else "N"
            for card in deck
        )

    while True:

        # Check for a repeated deck configuration.
        state = (normalize(player_a), normalize(player_b))

        if state in seen:
            return {
                "status": "loop",
                "cards": cards_played,
                "tricks": tricks
            }

        seen.add(state)

        pile = []
        penalty = 0
        last_payment_player = None

        while True:

            if current_player == 0:
                current_deck = player_a
            else:
                current_deck = player_b

            # Player cannot play a card.
            if not current_deck:

                winner = 1 - current_player

                if winner == 0:
                    player_a.extend(pile)
                else:
                    player_b.extend(pile)

                pile.clear()
                tricks += 1

                if not player_a or not player_b:
                    return {
                        "status": "finished",
                        "cards": cards_played,
                        "tricks": tricks
                    }

                # Trick winner starts the next round.
                current_player = winner
                break

            # Play the top card.
            card = current_deck.pop(0)
            pile.append(card)
            cards_played += 1

            # Payment card.
            if card in payment_cards:

                penalty = payment_cards[card]
                last_payment_player = current_player

                current_player = 1 - current_player

            else:

                if penalty > 0:

                    penalty -= 1

                    if penalty == 0:

                        # Payment completed: last payment card
                        # player collects the pile.
                        if last_payment_player == 0:
                            player_a.extend(pile)
                        else:
                            player_b.extend(pile)

                        pile.clear()
                        tricks += 1

                        if not player_a or not player_b:
                            return {
                                "status": "finished",
                                "cards": cards_played,
                                "tricks": tricks
                            }

                        # Trick winner starts the next round.
                        current_player = last_payment_player
                        break

                else:

                    # Ordinary card: switch players.
                    current_player = 1 - current_player
