def resistor_label(colors):
    colors_list = {
        'black'  : 0,
        'brown'  : 1,
        'red'    : 2,
        'orange' : 3,
        'yellow' : 4,
        'green'  : 5,
        'blue'   : 6,
        'violet' : 7,
        'grey'   : 8,
        'white'  : 9
    }

    tolerance = {
        'gold'   : '±5%',
        'brown'  : '±1%',
        'red'    : '±2%',
        'silver' : '±10%',
        'green'  : '±0.5%',
        'blue'   : '±0.25%',
        'violet' : '±0.1%',
        'grey'   : '±0.05%'
    }

    if len(colors) == 1:
        return "0 ohms"
        
    elif len(colors) == 4:
        result = int(str(colors_list[colors[0]]) + str(colors_list[colors[1]]) + '0' * colors_list[colors[2]])
        
    elif len(colors) == 5:
        result = int(str(colors_list[colors[0]]) + str(colors_list[colors[1]]) + str(colors_list[colors[2]]) + '0' * colors_list[colors[3]])

    # Skalowanie wartości z uwzględnieniem ułamków (np. 2.54 megaohms)
    if result >= 1000000000:
        val = result / 1000000000
        res_str = f"{val:g} gigaohms"
    elif result >= 1000000:
        val = result / 1000000
        res_str = f"{val:g} megaohms"
    elif result >= 1000:
        val = result / 1000
        res_str = f"{val:g} kiloohms"
    else:
        res_str = f"{result} ohms"
        
    # Dodanie tolerancji z ostatniego paska
    return f"{res_str} {tolerance[colors[-1]]}"