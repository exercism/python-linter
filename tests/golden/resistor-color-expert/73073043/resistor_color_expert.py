
def resistor_label(colors):
    label = ['black', 'brown', 'red', 'orange', 'yellow',
             'green', 'blue', 'violet', 'grey', 'white']

    tolerance = {
        'grey': '0.05',
        'violet': '0.1',
        'blue': '0.25',
        'green': '0.5',
        'brown': '1',
        'red': '2',
        'gold': '5',
        'silver': '10'
    }

    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        result = (label.index(colors[0]) * 10 +
                  label.index(colors[1]))
        multiplier = label.index(colors[2])
        tol = tolerance[colors[3]]

    elif len(colors) == 5:
        result = (label.index(colors[0]) * 100 +
                  label.index(colors[1]) * 10 +
                  label.index(colors[2]))
        multiplier = label.index(colors[3])
        tol = tolerance[colors[4]]

    result *= 10 ** multiplier

    if result >= 1000000:
        result = result / 1000000
        unit = "megaohms"
    elif result >= 1000:
        result = result / 1000
        unit = "kiloohms"
    else:
        unit = "ohms"

    return f"{result:g} {unit} ±{tol}%"
