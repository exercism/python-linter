def notation(v):
    if v >= 10**9:
        return f"{v / 10**9:g} gigaohms"

    if v >= 10**6:
        return f"{v / 10**6:g} megaohms"

    if v >= 10**3:
        return f"{v / 10**3:g} kiloohms"

    return f"{v:g} ohms"

def resistor_label(colors):
    if len(colors) == 1:
        return str(value(colors[0])) + " ohms"
    
    v = ohms(colors)
    v_string = notation(v)
    tolerance = tolerances[colors[-1]]
    return v_string + f" ±{tolerance}"
    


def ohms(colors):
    if len(colors) == 4:
        v = (value(colors[0]) * 10 + value(colors[1])) * 10 ** value(colors[2])
    elif len(colors) == 5:
        v = (value(colors[0]) * 100 + value(colors[1]) * 10 + value(colors[2])) * 10 ** value(colors[3]) 
    return v
    

def value(color):
    return codes.index(color)

codes = [
    "black",
    "brown",
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "violet",
    "grey",
    "white",
]

tolerances = {
    "grey":"0.05%",
    "violet":"0.1%",
    "blue":"0.25%",
    "green":"0.5%",
    "brown":"1%",
    "red":"2%",
    "gold":"5%",
    "silver":"10%",
}
