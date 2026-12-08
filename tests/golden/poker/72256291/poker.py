from collections import Counter

face_values = {"J": 11, "Q": 12, "K": 13, "A": 14} # Dictionary mapping face cards to their values

def parse_hand(hand):
    cards = hand.split()  # Split the hand string into individual cards

    values = []
    suits = []

    for card in cards:
        rank = card[:-1]  # Get the rank of the card (all characters except the last one)
        suit = card[-1]   # Get the suit of the card (the last character)
    
        if rank in face_values: # Check if the rank is a face card
            value = face_values[rank]  # Get the corresponding value from the face_values dictionary
        else: 
            value = int(rank)  # Convert the rank to an integer if it's not a face card 
              
        values.append(value)  # Append the value to the values list
        suits.append(suit)    # Append the suit to the suits list
        
    return values, suits  # Return the lists of values and suits

def describe_hand(values, suits):
    is_flush = len(set(suits)) == 1  # Check if all suits are the same (flush)
    counts = [count for rank, count in Counter(values).most_common()] # Get the counts of each value in the hand
    ranks = [rank for rank, count in Counter(sorted(values, reverse=True)).most_common()]  # Get the ranks of each value in the hand
    is_straight = len(set(values)) == 5 and max(values) - min(values) == 4  # Check if the hand is a straight
    if ranks == [14, 5, 4, 3, 2]:  # Check for the special case of a straight with Ace as the low card
        is_straight = True
        ranks = [5, 4, 3, 2, 1]  # Adjust the ranks for this special case
    return is_flush, is_straight, counts, ranks  # Return whether it's a flush, if it's a straight, and the counts and ranks of each value
    

def score_hand(is_flush, is_straight, counts):
    if is_straight and is_flush:
        return 8  # Straight flush
    elif counts == [4, 1]:
        return 7  # Four of a kind
    elif counts == [3, 2]:
        return 6  # Full house
    elif is_flush:
        return 5  # Flush
    elif is_straight:
        return 4  # Straight
    elif counts == [3, 1, 1]:
        return 3  # Three of a kind
    elif counts == [2, 2, 1]:
        return 2  # Two pair
    elif counts == [2, 1, 1, 1]:
        return 1 # One pair
    else:
        return 0
    
def best_hands(hands):
    scores = []
    
    for hand in hands:
        values, suits = parse_hand(hand)  # Parse the hand into values and suits
        is_flush, is_straight, counts, ranks = describe_hand(values, suits)  # Describe the hand
        score = score_hand(is_flush, is_straight, counts)  # Get the score of the hand
        scores.append((score, ranks, hand))  # Append the score and hand to the scores list
    
    best = max(scores)
    winners = [] 
    
    for score, ranks, hand in scores:
        if score == best[0] and ranks == best[1]:  # Check if the score and ranks match the best hand
            winners.append(hand)  # Append the hand to the winners list
    return winners