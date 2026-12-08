def is_criticality_balanced(temperature, neutrons_emitted):
    if (temperature < 800 
        and neutrons_emitted > 500
        and temperature * neutrons_emitted < 500000) :
            return True
    else :
        return False
    
def reactor_efficiency(voltage, current, theoretical_max_power):
    perVal = (voltage * current / theoretical_max_power)*100
    if 80 <= perVal:
        return "green"
    elif 60 <= perVal < 80:
        return "orange"
    elif 30 <= perVal < 60:
        return "red"
    elif perVal < 30:
        return "black"
    
def fail_safe(temperature, neutrons_produced_per_second, threshold):
    per90 = 90 * threshold / 100
    per10 = 10 * threshold / 100
    per_10 = threshold - per10
    per_20 = threshold + per10
    if temperature * neutrons_produced_per_second <= per90 :
        return "LOW"
    if per_10 <= temperature * neutrons_produced_per_second <= per_20:
        return "NORMAL"
    else:
        return "DANGER"
    
