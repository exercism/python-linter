def simulate_game(player_a, player_b):
    from collections import deque
    decks = [deque(player_a), deque(player_b)]
    penalty_values = {
        "J": 1,
        "Q": 2,
        "K": 3,
        "A": 4
    }
    total_cards = len(player_a) + len(player_b)
    cards_played = 0
    tricks = 0
    seen_states = set()
    starting_player = 0
    def normalize(deck):
        return tuple(
            card if card in penalty_values else "N"
            for card in deck
        )
    while True:
        state = (
            normalize(decks[0]),
            normalize(decks[1]),
            starting_player
        )
        if state in seen_states:
            return {
                "status": "loop",
                "cards": cards_played,
                "tricks": tricks
            }
        seen_states.add(state)
        pile = []
        current_player = starting_player
        penalty = 0
        last_penalty_player = None
        while True:
            deck = decks[current_player]
            if not deck:
                winner = 1 - current_player
                break
            card = deck.popleft()
            pile.append(card)
            cards_played += 1
            if card in penalty_values:
                penalty = penalty_values[card]
                last_penalty_player = current_player
                current_player = 1 - current_player
            elif penalty > 0:
                penalty -= 1
                if penalty == 0:
                    winner = last_penalty_player
                    break
            else:
                current_player = 1 - current_player
        decks[winner].extend(pile)
        tricks += 1
        starting_player = winner
        if len(decks[winner]) == total_cards:
            return {
                "status": "finished",
                "cards": cards_played,
                "tricks": tricks
            }