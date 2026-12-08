
import lasagna
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    "Essa função serve para determinar quantos minutos temos sobrando de cozimento"
    return EXPECTED_BAKE_TIME - elapsed_bake_time    
    
def preparation_time_in_minutes(layers):
    "Calcula o tempo de preparação de acordo com a quantidade de camadas, não o tempo para cozinhar cada camada"
    return PREPARATION_TIME * layers
    
def elapsed_time_in_minutes(number_of_layers,elapsed_bake_time):    
    "Calcula o tempo total já utilizado, somando preparação e tempo de forno."
    return preparation_time_in_minutes(number_of_layers)+ elapsed_bake_time
    
    