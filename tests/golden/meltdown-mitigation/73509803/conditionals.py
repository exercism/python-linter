"""Functions to prevent a nuclear meltdown."""
def is_criticality_balanced(temperature, neutrons_emitted):
    cond1 = temperature < 800
    cond2 = neutrons_emitted > 500
    cond3 = temperature*neutrons_emitted < 500000
    return True if cond1 and cond2 and cond3 else False
    """Verify criticality is balanced.

    Parameters:
        temperature (int or float): The temperature value in kelvin.
        neutrons_emitted (int or float): The number of neutrons emitted per second.

    Returns:
        bool: Is criticality balanced?

    Note:
        A reactor is said to be balanced in criticality if it satisfies the following conditions:
            - The temperature is less than 800 K.
            - The number of neutrons emitted per second is greater than 500.
            - The product of temperature and neutrons emitted per second is less than 500000.
    """


def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage*current
    percentage_value = (generated_power/theoretical_max_power)*100
    
    cond_green = percentage_value >= 80
    cond_orange = percentage_value < 80 and percentage_value >= 60
    cond_red = percentage_value < 60 and percentage_value >= 30
    cond_black = percentage_value < 30
    
    codes = [cond_green, cond_orange, cond_red, cond_black]
    efficiency = ['green', 'orange', 'red', 'black']

    if (codes[0] == True):
        return efficiency[0]
    elif (codes[1] == True):
        return efficiency[1]
    elif (codes[2] == True):
        return efficiency[2]
    elif (codes[3] == True):
        return efficiency[3]
    else:
        return None
    #for i,j in zip(codes, efficiency):
    #    if (codes[i] == True):
    #        return efficiency[j]
    """Assess reactor efficiency zone.

    Parameters:
        voltage (int or float): Voltage value.
        current (int or float): Current value.
        theoretical_max_power (int or float): The power level that corresponds to a 100% efficiency.

    Returns:
        str: One of ('green', 'orange', 'red', or 'black').

    Note:
        Efficiency can be grouped into 4 bands:
            1. green -> efficiency of 80% or more,
            2. orange -> efficiency of less than 80% but at least 60%,
            3. red -> efficiency below 60%, but still 30% or more,
            4. black ->  less than 30% efficient.

        The percentage value is calculated as
        (generated power/ theoretical max power)*100
        where generated power = voltage * current
    """

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    criticality = temperature * neutrons_produced_per_second
    lower_bound = 0.9 * threshold
    upper_bound = 1.1 * threshold

    if criticality < lower_bound:
        return 'LOW'
    elif lower_bound <= criticality <= upper_bound:
        return 'NORMAL'
    else:
        return 'DANGER'
    
    """Assess and return status code for the reactor.

    Parameters:
        temperature (int or float): The value of the temperature in kelvin.
        neutrons_produced_per_second (int or float): The neutron flux.
        threshold (int or float): The threshold for the category.

    Returns:
        str: One of ('LOW', 'NORMAL', 'DANGER').

    Note:
        1. 'LOW' -> `temperature * neutrons per second` < 90% of `threshold`
        2. 'NORMAL' -> `temperature * neutrons per second` +/- 10% of `threshold`
        3. 'DANGER' -> `temperature * neutrons per second` is not in the above-stated ranges
    """
