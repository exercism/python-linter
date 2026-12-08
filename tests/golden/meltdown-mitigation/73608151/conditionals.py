


def is_criticality_balanced(temperature, neutrons_emitted):
    Product = temperature*neutrons_emitted

    if (temperature <  800 ) and (neutrons_emitted>500) and (Product < 500000):
        result = True
        return result
    else:
        result = False
        return result



   

def reactor_efficiency(voltage, current, theoretical_max_power):
    generator_Power = voltage * current
    Percentage = (generator_Power / theoretical_max_power)*100

    if Percentage >= 80 :
        result = 'green'
        return result
    elif (Percentage >= 60) and (Percentage<80):
        result = 'orange'
        return result
    elif (Percentage >= 30) and (Percentage<60):
        result = 'red'
        return result
    else:
        result = 'black'
        return result
        
        
    

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    tHold = 0.9 * threshold
    tenten = temperature * neutrons_produced_per_second
    twoHold = 1.1 * threshold

    if tenten < tHold :
        result  = 'LOW'
        return result
    elif (tenten >= tHold) and   (tenten <= twoHold) :
        result  = 'NORMAL'
        return result
    else:
        result = 'DANGER'
        return result
        





