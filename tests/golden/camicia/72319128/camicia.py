def simulate_game(player_a, player_b):
    penalties = {
        "J": 1,
        "Q": 2,
        "K": 3,
        "A": 4
    }
    
    p1 = list(player_a)
    p2 = list(player_b)
    players_cards = [p1, p2]
    
    turn = 0
    central_pile = []
    trick = 0
    cards_played = 0
    
    active_penalty = 0
    penalty_issuer = None
    
    seen_states = set()

    def get_normalized_state(p0_deck, p1_deck):
        p0_normalized = tuple(c if c in penalties else "X" for c in p0_deck)
        p1_normalized = tuple(c if c in penalties else "X" for c in p1_deck)
        return (p0_normalized, p1_normalized)

    seen_states.add(get_normalized_state(players_cards[0], players_cards[1]))

    while True:
        if not players_cards[turn]:
            opponent = (turn + 1) % 2
            players_cards[opponent].extend(central_pile)
            central_pile = []
            trick += 1
            break

        card = players_cards[turn].pop(0)
        central_pile.append(card)
        cards_played += 1

        if card in penalties:
            active_penalty = penalties[card]
            penalty_issuer = turn
            turn = (turn + 1) % 2
        else:
            if active_penalty > 0:
                active_penalty -= 1
                
                if active_penalty == 0:
                    players_cards[penalty_issuer].extend(central_pile)
                    central_pile = []
                    trick += 1
                    
                    turn = penalty_issuer
                    penalty_issuer = None
                    
                    if players_cards[0] and players_cards[1]:
                        state = get_normalized_state(players_cards[0], players_cards[1])
                        if state in seen_states:
                            return {
                                "status": "loop",
                                "cards": cards_played,
                                "tricks": trick
                            }
                        seen_states.add(state)
                    else:
                        break
            else:
                turn = (turn + 1) % 2

    return {
        "status": "finished",
        "cards": cards_played,
        "tricks": trick
    }