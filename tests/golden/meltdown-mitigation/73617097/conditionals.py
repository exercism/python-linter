def is_criticality_balanced(temperature, neutrons_emitted):
    return (
        temperature < 800 and neutrons_emitted > 500 and (temperature * neutrons_emitted) < 500000
    )
#Define true se as 3 situacoes estiverem condizendo com os valores
def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    percentage = (generated_power / theoretical_max_power) * 100

    if percentage >= 80:
        return "green"
    elif percentage >= 60:
        return "orange"
    elif percentage >= 30:
        return "red"
    else:
       return "black"
#se nao condizer com algum numero, ele vai tentar o proximo

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    criticality = temperature * neutrons_produced_per_second
    if criticality < 0.9 * threshold:
        return "LOW"
    elif criticality <= 1.1 * threshold:
        return "NORMAL"
    else:
        return "DANGER"