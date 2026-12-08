"""Module providing function to calculate the points scored in a single toss of a Darts game."""
def score(x, y):
    """Function to calculate the points scored in a single toss of a Darts game."""
    import math
    distance_to_center = math.sqrt(x**2 + y**2)
    if distance_to_center > 10:
        #the dart lands outside the target
        return 0
    if distance_to_center > 5:
        #the dart lands in the outer circle of the target
        return 1
    if distance_to_center > 1:
        #the dart lands in the middle circle of the target
        return 5
    #the dart lands in the inner circle of the target
    return 10