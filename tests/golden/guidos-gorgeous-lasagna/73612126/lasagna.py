
import lasagna
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    "Essa função serve para determinar quantos minutos temos sobrando de cozimento"
    return EXPECTED_BAKE_TIME - elapsed_bake_time    
    
def preparation_time_in_minutes(layers):
    "Essa função calcula quanto tempo demora para cozinhar cada camada"
    return PREPARATION_TIME * layers
    
def elapsed_time_in_minutes(number_of_layers,elapsed_bake_time):    
    "Essa função calcula quanto tempo temos para cozinhar tudo baseado na quantidade de camadas da Lasanha"
    return preparation_time_in_minutes(number_of_layers)+ elapsed_bake_time
    
    