BANDS = {'black': 0, 'brown': 1, 'red': 2, 'orange': 3, 'yellow': 4, 'green': 5, 'blue': 6, 'violet': 7, 'grey': 8, 'white': 9}

TOLERANCE = {'brown': '±1%', 'red': '±2%', 'gold': '±5%', 'silver': '±10%', 'green': '±0.5%', 'blue': '±0.25%', 'violet': '±0.1%', 'grey': '±0.05%'}
   
def resistor_label(colors):
    if len(colors) == 1:
        return '0 ohms'
    tolerance = colors[-1]
    if len(colors) == 4:
        val_1, val_2, val_3, multiplier = [0, *[BANDS[color] for color in colors][:-1]]
        
    if len(colors) == 5:
        val_1, val_2, val_3, multiplier =[BANDS[color] for color in colors[:-1]]
        
    ohms = str((val_1*100 + val_2*10 + val_3)* 10**multiplier)
    if len(ohms) < 4:
        prefix = ''
        ohms = int(ohms)
    elif len(ohms) < 7:
        prefix = 'kilo'
        ohms = int(ohms)/10**3
    elif len(ohms) < 10:
        prefix = 'mega'
        ohms = int(ohms)/10**6
    else:
        prefix = 'giga'
        ohms = int(ohms)/10**9
    if ohms == int(ohms):
        ohms = int(ohms)
    return f"{ohms} {prefix}ohms {TOLERANCE[tolerance]}"