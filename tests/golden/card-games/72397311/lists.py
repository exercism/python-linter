"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
   number_list = [number,number + 1 ,number + 2]
   return number_list
print(get_rounds(27))


def concatenate_rounds(rounds_1, rounds_2):
    number_list = rounds_1 + rounds_2
    return number_list
print(concatenate_rounds([27,28,29],[35,36]))


def list_contains_round(rounds, number):
    if number in rounds :
       return True
    else:
        return False
print(list_contains_round([27,28,29],29))


def card_average(hand):
    number = len(hand)
    toplam = sum(hand)
    ortalama = toplam / number
    return ortalama
print(card_average([5,6,7]))
    
    

def approx_average_is_average(hand):
    number_one = hand[0]
    number_two = hand[-1]
    toplam = number_one + number_two
    ortalama = toplam / 2
    ortadaki = hand[len(hand)//2]
    if card_average(hand) == ortalama or card_average(hand) == ortadaki :
        return True
    else:
        return False
print(approx_average_is_average([1,2,3]))
    


def average_even_is_average_odd(hand):
    çift_sayılar = hand[::2]
    tek_sayılar = hand[1::2]
    çift_toplam = sum(çift_sayılar)
    tek_toplam = sum(tek_sayılar)
    çift_ortalama = çift_toplam / len(çift_sayılar)
    tek_ortalama = tek_toplam / len(tek_sayılar)
    if çift_ortalama == tek_ortalama:
        return True
    else:
        return False 
print(average_even_is_average_odd([1,2,3]))

    

def maybe_double_last(hand):
    if hand[-1] == 11:
       hand[-1] = hand[-1] * 2
       return hand 
    else:
       return hand 
print(maybe_double_last([5,9,11]))
