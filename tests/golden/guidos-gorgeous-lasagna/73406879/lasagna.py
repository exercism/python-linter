"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO (student): define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME = 40 
PREPARATION_TIME = 2 

#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(elapsed_bake_time):
    "Calculates the bake time remaining"
    minutes = EXPECTED_BAKE_TIME - elapsed_bake_time
    return minutes
    
print(f"bake time remaining", bake_time_remaining(10))    

  

#TODO (student): Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.
def preparation_time_in_minutes(layers):
    "Calculates the preparation time in minutes"
    total_in_minutes = PREPARATION_TIME * layers  
    return total_in_minutes

print(f"preparation time in minutes", preparation_time_in_minutes(3))

#TODO (student): define the 'elapsed_time_in_minutes()' function below.



def elapsed_time_in_minutes(layers, elapsed_bake_time):
    """Calculate the total time spent preparing and baking."""

    preparation = preparation_time_in_minutes(layers)

    total = preparation + elapsed_bake_time

    return total
print(f"elapsed time in minutes", elapsed_time_in_minutes(3, 40))
# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)