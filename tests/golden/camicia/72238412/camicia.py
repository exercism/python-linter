def simulate_game(deck_a, deck_b):
    """
    Simulates the Camicia card game between Player A and Player B.
    
    Inputs:
      deck_a: list of strings/chars representing Player A's initial deck
      deck_b: list of strings/chars representing Player B's initial deck
      
    Returns:
      A dictionary with keys: status, cards, tricks
    """
    a = list(deck_a)
    b = list(deck_b)
    pile = []
    
    cards_played = 0
    tricks_collected = 0
    
    current_player = 'A'
    penalty_due = 0
    last_payment_card_player = None
    
    # Helper to standardise state for loop detection (ignoring exact number values)
    def get_normalized_state(d_a, d_b, central_pile, turn, p_due, p_player):
        def normalize(deck):
            return tuple('N' if str(card).isdigit() or card in ['2','3','4','5','6','7','8','9','10'] else card for card in deck)
        return (normalize(d_a), normalize(d_b), normalize(central_pile), turn, p_due, p_player)

    visited_states = set()
    
    # Save the initial configuration
    initial_state = get_normalized_state(a, b, pile, current_player, penalty_due, last_payment_card_player)
    visited_states.add(initial_state)

    penalty_values = {'J': 1, 'Q': 2, 'K': 3, 'A': 4}

    while True:
        active_deck = a if current_player == 'A' else b
        opponent_player = 'B' if current_player == 'A' else 'A'
        
        # Check if active player is out of cards when they need to play
        if not active_deck:
            opponent_deck = b if opponent_player == 'B' else a
            opponent_deck.extend(pile)
            pile = []
            tricks_collected += 1
            break
            
        # Play the top card
        card = active_deck.pop(0)
        pile.append(card)
        cards_played += 1
        
        # Check if the played card is a payment card
        if card in penalty_values:
            penalty_due = penalty_values[card]
            last_payment_card_player = current_player
            current_player = opponent_player
            
        # Standard number card
        else:
            if penalty_due > 0:
                penalty_due -= 1
                if penalty_due == 0:
                    # Penalty fully paid without interruption
                    collector_deck = a if last_payment_card_player == 'A' else b
                    collector_deck.extend(pile)
                    pile = []
                    tricks_collected += 1
                    
                    if not a or not b:
                        break
                        
                    current_player = last_payment_card_player
                    penalty_due = 0
                    last_payment_card_player = None
            else:
                # Normal alternate turn mechanics
                current_player = opponent_player

        # Snapshot state and evaluate loop condition
        state = get_normalized_state(a, b, pile, current_player, penalty_due, last_payment_card_player)
        if state in visited_states:
            return {
                "status": "loop",
                "cards": cards_played,
                "tricks": tricks_collected
            }
        visited_states.add(state)
        
        # Immediate game over assessment
        if (not a and current_player == 'A') or (not b and current_player == 'B'):
            collector_deck = b if current_player == 'A' else a
            collector_deck.extend(pile)
            pile = []
            tricks_collected += 1
            break

    return {
        "status": "finished",
        "cards": cards_played,
        "tricks": tricks_collected
    }
