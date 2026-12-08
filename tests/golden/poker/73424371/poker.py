def best_hands(hands):
    if not hands:
        return []

    scored_hands = []
    for hand in hands:
        score = evaluate_hand(hand)
        scored_hands.append((score, hand))

    scored_hands.sort(key=lambda x: x[0], reverse=True)
    
    best_score = scored_hands[0][0]
    
    return [hand for score, hand in scored_hands if score == best_score]


def evaluate_hand(hand_str):
    value_map = {'J': 11, 'Q': 12, 'K': 13, 'A': 14}
    
    cards = hand_str.split()
    parsed_cards = []
    
    for card in cards:
        val_str = card[:-1]
        suit = card[-1]
        val = int(value_map.get(val_str, val_str))
        parsed_cards.append((val, suit))
        
    parsed_cards.sort(key=lambda x: x[0], reverse=True)
    
    values = [c[0] for c in parsed_cards]
    suits = [c[1] for c in parsed_cards]
    
    is_flush = len(set(suits)) == 1
    
    is_straight = False
    unique_values = sorted(list(set(values)), reverse=True)
    if len(unique_values) == 5:
        if unique_values[0] - unique_values[4] == 4:
            is_straight = True
        elif unique_values == [14, 5, 4, 3, 2]: 
            is_straight = True
            values = [5, 4, 3, 2, 1]  

    from collections import Counter
    counts = Counter(values)
    sorted_counts = sorted(counts.items(), key=lambda x: (x[1], x[0]), reverse=True)
    
    freq_values = [item[0] for item in sorted_counts]
    frequencies = [item[1] for item in sorted_counts]
    
    # 8: (Straight Flush)
    # 7: (Four of a Kind)
    # 6: Full House
    # 5: (Flush)
    # 4: (Straight)
    # 3: (Three of a Kind)
    # 2: pareja (Two Pair)
    # 1: (One Pair)
    # 0: (High Card)
    
    if is_straight and is_flush:
        category = 8
    elif frequencies == [4, 1]:
        category = 7
    elif frequencies == [3, 2]:
        category = 6
    elif is_flush:
        category = 5
    elif is_straight:
        category = 4
    elif frequencies == [3, 1, 1]:
        category = 3
    elif frequencies == [2, 2, 1]:
        category = 2
    elif frequencies == [2, 1, 1, 1]:
        category = 1
    else:
        category = 0
        
    # Retornamos una tupla: (categoría, y los valores ordenados por frecuencia/desempate)
    return (category, freq_values)
