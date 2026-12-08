"""Functions to prevent a nuclear meltdown."""
TEMPERATURA_MÁXIMA = 800
NUMERO_NEUTRONS_NECESSÁRIOS = 500
PRODUTO_NEUTRONS_SEGUNDO = 500000

def is_criticality_balanced(temperature, neutrons_emitted):
    if temperature < TEMPERATURA_MÁXIMA and neutrons_emitted > NUMERO_NEUTRONS_NECESSÁRIOS and (temperature * neutrons_emitted) < PRODUTO_NEUTRONS_SEGUNDO:
        return True
    return False

def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    percentual = ((generated_power/theoretical_max_power)*100)
    color = "black"

    if percentual >= 80.0:
        color = "green"
    elif  80.0 > percentual >= 60.0:
        color = "orange"
    elif 60.0 > percentual >= 30.0:
        color = "red"

    return color

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    basePercentual = ((temperature * neutrons_produced_per_second)*100)/threshold   
    status = "DANGER"
    
    if basePercentual < 90.0:
        status = "LOW"
    elif 110.0 >= basePercentual >=  90.0:
        status = "NORMAL"
    return status

