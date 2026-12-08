RESISTOR = {'black': 0, 'brown': 1, 'red': 2, 'orange': 3, 'yellow': 4, 'green': 5, 'blue': 6, 'violet': 7, 'grey': 8, 'white': 9,}

def color_code(color):
    return RESISTOR.get(color)


def colors():
    color_list = []
    for color in RESISTOR.keys():
        color_list.append(color)
    return color_list
