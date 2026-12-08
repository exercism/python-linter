



PREPARATION_TIME = 2
EXPECTED_BAKE_TIME = 40
def bake_time_remaining(oventime):
    """função de quanto tempo sobra"""
    return EXPECTED_BAKE_TIME - oventime
    """ faz a subtração do tempo esperado e de quanto tempo ficou no forno e retorna o resultado."""
    bake_time_remaining(30)
    """aqui e definido o valor do paramento do bake_time_remaining."""
def preparation_time_in_minutes(number_of_layers):
    """quanto tempo para cada camada"""
    return PREPARATION_TIME * number_of_layers
    """aqui e feito a multiplicação para saber quanto tempo leva cada camada da lasanha."""
    preparation_time_in_minutes(2)
    """aqui e dado o valor de quantas camadas seram preparadas."""
    
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """quanto tempo leva no total"""
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    """aqui e feito a chamada da função preparation_time_in_minutes e somado com o tempo que ficou no forno."""
    elapsed_time_in_minutes(30)
    """aqui e dado o tempo do forno."""
   
   

    


