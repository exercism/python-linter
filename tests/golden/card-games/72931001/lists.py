"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""

def get_valeur(carte):
    
    faces = "KQJ"

    if carte == "A":
        return 1
    elif (str(carte) in faces):
        return 10
    else: 
        return carte

        

def get_rounds(number):
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """

    rondes = [number, number + 1, number + 2]

    # print(rondes)
    return rondes

# get_rounds(12)


def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """

    # print (rounds_1 + rounds_2)
    return rounds_1 + rounds_2

# concatenate_rounds([12,13], [7,8])


def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """

    # print(number in rounds)
    return number in rounds

# list_contains_round([8,9,19], 9)


def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """

    faces = "KQJ"
    valeur = 0

    for carte in hand:
        if carte == "A":
            valeur += 1
        elif (str(carte) in faces):
            valeur += 10
        else: 
            valeur += carte

    moyenne = valeur / len(hand)

    # print(moyenne)
    return moyenne

# card_average(["K",3,8,"A",10,7])


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """

    faces = "KQJ"
    valeur = []

    for carte in hand:
        if carte == "A":
            valeur.append(1)
        elif (str(carte) in faces):
            valeur.append(10)
        else: 
            valeur.append(carte)

    # if len(hand) % 2 == 0:
    #     middle = len(hand)/2
    #     middle = hand[middle]
    middle = len(hand)/2
    middle = hand[int(middle)]
    millieu = (valeur[0] + valeur[-1]) / 2

    # print((millieu == card_average(hand)) or middle == card_average(hand))
    return (millieu == card_average(hand)) or middle == card_average(hand)

approx_average_is_average([1, 2, 4, 5, 8])


def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """
    pair = []
    impair = []

    for carte in hand:
        valeur = get_valeur(carte)
        if valeur % 2 == 0:
            pair.append(valeur)
    impair.append(valeur)

    # print((sum(pair) / len(pair))  == (sum(impair) /len(impair)))
    return (sum(pair) / len(pair))  == (sum(impair) /len(impair))

# average_even_is_average_odd(["K",3,8,"A",10,7])


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """

    valeur =  []
    hand_list = []

    for chose in hand:
        if isinstance(chose, (list, tuple)):
            hand_list.append(list(chose))
        else:
            hand_list.append(list(chose))


    for chose in hand_list:
        if isinstance(chose, (list, tuple)):
            if (chose[-1] == "J") or chose[-1] == 11:
                chose[-1] = 22
                valeur.append(chose)
            else:
                valeur.append(chose)

        else:
            for carte in hand_list:
                if (hand[-1] == "J") or hand[-1] == 11:
                    carte[-1] = 22
            valeur.append(carte)


    print(valeur)
    return valeur

maybe_double_last([(1, 2, 11), (5, 9, 11), (5, 9, 10), (1, 2, 3), (1, 11, 8)]) 
