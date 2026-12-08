"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO (student): define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME=40
PREPARATION_TIME=30


#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(elapsed_bake_time):
    """
    Calculate the amount of bake time remaining
    """

    
    time_remaining=EXPECTED_BAKE_TIME-elapsed_bake_time
    return time_remaining
    

def preparation_time_in_minutes(P):
    """
    Calculate the preperation time in minutes.

    P= Number of layers that the lasagne will consist of, each layer takes 2 mins to prepare
    
    """
    PREPARATION_TIME=P*2
    return PREPARATION_TIME




#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(t,p):
    """
    Calculate the elapsed time in minutes.

    Keyword Arguments:
    t=Elapsed bake time in minutes
    p=Number of lasagne layers
    """
    elapsed_time_in_minutes=t*2+p
    return elapsed_time_in_minutes



# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
