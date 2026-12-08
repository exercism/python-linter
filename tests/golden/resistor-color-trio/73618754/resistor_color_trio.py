def label(colors):
    color_value = {
        'black': 0, 'brown': 1, 'red': 2, 'orange': 3, 'yellow': 4,
        'green': 5, 'blue': 6, 'violet': 7, 'grey': 8, 'white': 9
    }
    om = color_value[colors[2]]
    a, b = colors[:2]
    total = (color_value[a] * 10 + color_value[b]) * 10**om

    if total >= 10**9:
        val = total / 10**9
        unit = 'gigaohms'
    elif total >= 10**6:
        val = total / 10**6
        unit = 'megaohms'
    elif total >= 10**3:
        val = total / 10**3
        unit = 'kiloohms'
    else:
        return f'{total} ohms'

    return f'{val:g} {unit}'
    pass