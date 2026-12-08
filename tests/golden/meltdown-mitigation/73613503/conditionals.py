"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    if temperature < 800 and neutrons_emitted > 500 and (temperature * neutrons_emitted) < 500000:
        return True
    else:
        return False


def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    effi_band = (generated_power/ theoretical_max_power)*100
    if effi_band >= 80:
        return "green"
    elif effi_band < 80 and effi_band >= 60:
        return "orange"
    elif effi_band < 60 and effi_band >= 30:
        return "red"
    else:
        return "black"

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    if (temperature * neutrons_produced_per_second) < (0.9*threshold):
        return "LOW"
    elif (temperature * neutrons_produced_per_second) <= (1.1*threshold) and (temperature * neutrons_produced_per_second) >= (0.9*threshold) :
        return "NORMAL"
    else:
        return "DANGER"

