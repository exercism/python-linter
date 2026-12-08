"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    if temperature * neutrons_emitted < 500000:
        if  500 < neutrons_emitted  :
            if temperature < 800 :
                return True
            else:
                return False
        else:
            return False
    else: 
        return False

def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    percentage = (generated_power/theoretical_max_power)*100
    
    if 80 <= percentage :
        return 'green'
    elif 60 <= percentage <= 80 :
        return 'orange'
    elif  30 <= percentage <= 60 :
        return 'red'
    else:
        return 'black'


def fail_safe(temperature, neutrons_produced_per_second, threshold):

    value = temperature * neutrons_produced_per_second
    
    if value < (threshold * (90/100)):
        return 'LOW'
    elif 0 <= value <= (threshold + threshold*( 10/100)) :
        return 'NORMAL'
    elif value < 0 or (threshold + threshold*( 10/100)) :
        return 'DANGER'
  
