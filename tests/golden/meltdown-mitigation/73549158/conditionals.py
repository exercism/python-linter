"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    product = temperature * neutrons_emitted
    return True if temperature < 800 and neutrons_emitted > 500 and product <500000 else False


def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    efficiency = (generated_power/theoretical_max_power)*100

    if efficiency >= 80:
        return "green"
    elif efficiency >= 60:
        return "orange"
    elif efficiency >= 30:
        return "red"
    else:
        return "black"
    


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """""
    1. 'LOW' -> `temperature * neutrons per second` < 90% of `threshold`
    2. 'NORMAL' -> `temperature * neutrons per second` +/- 10% of `threshold`
    3. 'DANGER' -> `temperature * neutrons per second` is not in the above-stated ranges
    """
    mechanism = temperature * neutrons_produced_per_second
    if mechanism < threshold*0.90:
        return "LOW"
    elif mechanism < threshold*0.10 + threshold:
        return "NORMAL"
    else :
        return "DANGER"
    
    
    
    

    
