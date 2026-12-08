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

prefixes = [
    (1e0, ""),
    (1e3, "kilo"),
    (1e6, "mega"),
    (1e9, "giga")
]

def label(colors):
    resistance = color_list.index(colors[0])*10
    resistance += color_list.index(colors[1])
    resistance *= 10**(color_list.index(colors[2]))

    result = str(resistance)
    if not resistance:
        return "0 ohms"
    for i in prefixes:
        if resistance > i[0]:
            result = "%d %sohms" %(resistance/i[0], i[1])

    return result

    
            
