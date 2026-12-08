def resistor_label(colors):
    values = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4, "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9}
    percents = {"grey" : 0.05, "violet" : 0.1, "blue" : 0.25, "green" : 0.5, "brown" : 1, "red" : 2, "gold" : 5, "silver" : 10}
    if len(colors) == 1:
        return f"{values[colors[0]]} ohms"
    if len(colors) == 4:
        
        resistance = (10*values[colors[0]] + values[colors[1]])* (10**values[colors[2]])
        tolerance = percents[colors[-1]]
    elif len(colors) == 5:
        
        resistance = (100*values[colors[0]] + 10*values[colors[1]] + values[colors[2]])*(10**values[colors[3]])
        tolerance = percents[colors[-1]]
    if resistance >= 1000000:
        return f"{resistance/1000000:g} megaohms ±{tolerance}%"
    elif resistance >= 1000:
        return f"{resistance/1000:g} kiloohms ±{tolerance}%"
    else:
        return f"{resistance:g} ohms ±{tolerance}%"
        
        
    
