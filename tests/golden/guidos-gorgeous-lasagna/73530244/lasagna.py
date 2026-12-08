"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO (student): define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 0

#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
import time

def bake_time_remaining(backdauer):
    """ berechnet die restliche Backdauer"""
    return EXPECTED_BAKE_TIME-backdauer


def preparation_time_in_minutes(number_of_layers):
    """ berechnet die zubereitungszeit"""
    return number_of_layers*2

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """berechnet die vergangene Zeit"""
    return preparation_time_in_minutes(number_of_layers)+elapsed_bake_time

restzeit=bake_time_remaining(20)
print('Die restliche Backzeit beträgt: '+str(restzeit))
zubereitungszeit=preparation_time_in_minutes(3)
print('Die restliche Backzeit beträgt: '+str(zubereitungszeit))
vergangeneZeit=elapsed_time_in_minutes(3, 10)
print('Die restliche Backzeit beträgt: '+str(vergangeneZeit))

    


#TODO (student): Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.



#TODO (student): define the 'elapsed_time_in_minutes()' function below.



# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
