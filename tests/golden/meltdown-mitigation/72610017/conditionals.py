"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    """Verify criticality is balanced.
Parameters:temperature (int or float): The temperature value in kelvin.
eutrons_emitted (int or float): The number of neutrons emitted per second.

    Returns:
        bool: Is criticality balanced?

    Note:
        A reactor is said to be balanced in criticality if it satisfies the following conditions:
            - The temperature is less than 800 K.
            - The number of neutrons emitted per second is greater than 500.
            - The product of temperature and neutrons emitted per second is less than 500000.

    """
    product = temperature * neutrons_emitted

    if temperature < 800 and neutrons_emitted > 500 and product < 500000:
        return True
    else:
        return False
is_criticality_balanced(750, 600)
    
pass



def reactor_efficiency(voltage, current, theoretical_max_power):
    Generated_power = voltage * current
    efficiency = Generated_power / theoretical_max_power * 100
    
    if efficiency >= 80:
        #print("green")
        return 'green'

    elif efficiency >= 60:
        #print("orange")
        return 'orange'

    elif efficiency >= 30:
        #print("red")
        return "red"

    else:
        #print(black)
        return 'black'
        
reactor_efficiency(200, 50, 15000)

    
    

def fail_safe(temperature, neutrons_produced_per_second, threshold):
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
    result = temperature * neutrons_produced_per_second
    
    if result < threshold * 0.9:
        print('LOW')
        return 'LOW'

    elif result <= threshold * 1.1:
        print('NORMAL')
        return 'NORMAL'
    else:
        print('DANGER')
        return 'DANGER'
        fail_safe(temperature=1000, neutron_produced_per_second=30, thresold=5000)
