COLORS = {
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

PREFIXES = {
    9: 'giga',
    6: 'mega',
    3: 'kilo',
    0: ''
}


def label(colors):
    if COLORS[colors[1]]:
        mantissa, power_of_10 = COLORS[colors[0]] * 10 + COLORS[colors[1]], COLORS[colors[2]]
    else:
        mantissa, power_of_10 = COLORS[colors[0]], COLORS[colors[2]] + 1
    prefix = PREFIXES[0]
    for zeros_for_prefix in PREFIXES:
        if power_of_10 >= zeros_for_prefix:
            power_of_10 -= zeros_for_prefix
            prefix = PREFIXES[zeros_for_prefix]
            break
    return f'{str(mantissa * (10 ** power_of_10))} {prefix}{'ohms'}'
