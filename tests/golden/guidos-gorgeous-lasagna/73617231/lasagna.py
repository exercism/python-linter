"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#constantes

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

"""__doc__ calculando el tiempo restante de preparacion"""
def bake_time_remaining(elapsed_bake_time:int):
    """__doc__ se calcula restando exprected_bake_time con el parametro"""
    elapsed_bake_time = EXPECTED_BAKE_TIME - elapsed_bake_time
    return elapsed_bake_time
    
"""__doc__ calculando el tiempo de preparación en minutos""" 
def preparation_time_in_minutes(cantidad_pasos_receta):
    """__doc__ multiplicar el tiempo de preparacion por la cantidad de pasos de la receta
    """
    return cantidad_pasos_receta*PREPARATION_TIME

"""__doc__ tiempo total de la preparación de la receta de Guido"""
def elapsed_time_in_minutes(cantidad_pasos_receta,elapsed_bake_time):
    """__doc__Parameters -- The number of layers for the dish and the total time elapsed
        Returns    -- (int) The total overall time for the entire dish to be served
    """
    preparacion_tiempo = preparation_time_in_minutes(cantidad_pasos_receta)
    bake_time = EXPECTED_BAKE_TIME - bake_time_remaining(elapsed_bake_time)
    
    return preparacion_tiempo + bake_time
    
###__doc__ esta funcion toma dos parámetros para calcular el tiempo total de preparacion de la receta
