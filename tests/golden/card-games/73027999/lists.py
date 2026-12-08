def get_rounds(number):
    rounds = [number]
    for i in range(0,2):
        number = number + 1
        rounds.append(number)
    return rounds
    
def concatenate_rounds(rounds_1, rounds_2):
    return rounds_1 + rounds_2
    
def list_contains_round(rounds, number):
    return number in rounds
    
def card_average(hand):
    return sum(hand)/len(hand)
    
def approx_average_is_average(hand):
    first_and_last_avg = (hand[0]+hand[-1])/2
    median_slice = int((len(hand))/2)
    median_avg = hand[median_slice]
    if (first_and_last_avg == card_average(hand)) or (median_avg == card_average(hand)):
        return True
    else:
        return False
        
def average_even_is_average_odd(hand):
    even_avg = sum(hand[::2])/len(hand[::2])
    odd_avg = sum(hand[1::2])/len(hand[1::2])
    return even_avg == odd_avg
    
def maybe_double_last(hand):
    if hand[-1] == 11:
        hand[-1] = 22
    else:
        hand = hand
    return hand