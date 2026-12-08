"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    return temperature < 800 and neutrons_emitted > 500 and temperature *      neutrons_emitted < 500000


def reactor_efficiency(voltage, current, theoretical_max_power):
    if ((voltage * current) / theoretical_max_power) >= 0.8: 
        colour = "green" 
    elif 0.6 <= ((voltage * current) / theoretical_max_power) < 0.8:
        colour = "orange" 
    elif 0.3 <= ((voltage * current) / theoretical_max_power) < 0.6:
        colour = "red"
    elif ((voltage * current) / theoretical_max_power) < 0.3:
        colour = "black"
    return colour 


 

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    critical = temperature * neutrons_produced_per_second
    lower = 0.9 * threshold 
    upper = 1.1 * threshold 

    if critical < 0.9 * threshold:
        return "LOW"
    elif lower <= critical <= upper:
        return "NORMAL"
    else:
        return "DANGER"


   
