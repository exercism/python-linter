color_list = [
    "black",
    "brown",
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "violet",
    "grey",
    "white"
]

color_values = {color: value for value, color in enumerate(color_list)}

prefixes = [
    (1e0, ""),
    (1e3, "kilo"),
    (1e6, "mega"),
    (1e9, "giga")
]

tolerance = [
    ("silver", "10%"),
    ("gold", "5%"),
    ("red", "2%"),
    ("brown", "1%"),
    ("green", "0.5%"),
    ("blue", "0.25%"),
    ("violet", "0.1%"),
    ("grey", "0.05%")
]

def resistor_label(colors):
    resistance = 0
    match len(colors):
        case 1:
            resistance = color_values[colors[0]]
        case 4|5:
            for color in colors[:-2]:
                resistance = resistance*10 + color_values[color]
            resistance *= 10**(color_list.index(colors[-2]))
            tol_indicator = colors[-1]
            
    if not resistance:
        return "0 ohms"
        
    for i in prefixes:
        if resistance >= i[0]:
            result = f"{resistance/i[0]:g} {i[1]:s}ohms"
    
    tol_index = next(i for i, res_tolerance in enumerate(tolerance) if res_tolerance[0] == tol_indicator)
    
    return result + " ±" + tolerance[tol_index][1]

            
