def resistor_label(colors):

    cipher1 = ['black','brown','red', 'orange', 'yellow', 'green', 'blue', 'violet', 'grey', 'white']
    cipher2 = {'grey':'±0.05%','violet':'±0.1%','blue':'±0.25%', 'green':'±0.5%', 'brown':'±1%', 'red':'±2%', 'gold':'±5%', 'silver':'±10%'}
    number = ''
    if len(colors) == 4:
        exp = 10 ** cipher1.index(colors[2])
        number = ((cipher1.index(colors[0])*10) + cipher1.index(colors[1])) * exp
        tol = cipher2[colors[3]]
    elif len(colors) == 5:
        exp = 10 ** cipher1.index(colors[3])
        number = ((cipher1.index(colors[0])*100) + (cipher1.index(colors[1])*10) + cipher1.index(colors[2])) * exp
        tol = cipher2[colors[4]]
    elif len(colors) == 1:
        return str(cipher1.index(colors[0])) + ' ohms'

    if len(str(number)) >= 10:
        return f'{number/1000000000:g} gigaohms {tol}'
        
    elif len(str(number)) >= 7:
        return f'{number/1000000:g} megaohms {tol}'
        
    elif len(str(number)) >= 4:
        return f'{number/1000:g} kiloohms {tol}'
    else:
        return f'{number:g} ohms {tol}'
    