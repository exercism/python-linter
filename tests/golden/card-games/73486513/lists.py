"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    rounds = [number]
    while len(rounds) < 3:
        rounds.append(rounds[-1] + 1)
    return rounds

def concatenate_rounds(rounds_1, rounds_2):
    return rounds_1 + rounds_2

def list_contains_round(rounds, number):
    return number in rounds

def card_average(hand):
    return sum(hand) / len(hand)

from statistics import median
def approx_average_is_average(hand):
    if (hand[0] + hand[-1])/2 == sum(hand) / len(hand):
        return True
    if median(hand) == sum(hand) / len(hand):
        return True
    else:
        return False

def average_even_is_average_odd(hand):
    even_index = hand[::2]
    odd_index = hand[1::2]
    return sum(even_index)/len(even_index) == sum(odd_index)/len(odd_index)

def maybe_double_last(hand):
    if hand[-1] == 11:
        hand[-1] = 22
    return hand
        