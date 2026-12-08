"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    if temperature < 800 and neutrons_emitted > 500 and temperature*neutrons_emitted < 500000:
        return True
    else:
        return False

def reactor_efficiency(voltage, current, theoretical_max_power):
    if ((voltage * current)/theoretical_max_power)*100 >= 80:
        color = 'green'
    elif 80 > ((voltage * current)/theoretical_max_power)*100 >= 60:
        color = 'orange'
    elif 60 > ((voltage * current)/theoretical_max_power)*100 >= 30:
        color = 'red'
    elif ((voltage * current)/theoretical_max_power)*100 <= 30:
        color = 'black'
    return color

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    if temperature * neutrons_produced_per_second < 0.9*threshold:
        state = 'LOW'
    elif threshold - 0.1*threshold < temperature * neutrons_produced_per_second <= threshold + 0.1*threshold:
        state = 'NORMAL'
    else:
        state = 'DANGER'
    return state
