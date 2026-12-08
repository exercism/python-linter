def value(colors):
    color_value={
        'black': 0,
        'brown': 1,
        'red': 2,
        'orange': 3,
        'yellow': 4,
        'green': 5,
        'blue': 6,
        'violet': 7,
        'grey': 8,
        'white': 9
    }
    a,b=colors[:2]
    return color_value[a] * 10 + color_value[b]
    pass
