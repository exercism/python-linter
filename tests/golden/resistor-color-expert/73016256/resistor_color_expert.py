"""Takes list of colors on a resistor and calculates the resistance in ohms"""
from math import trunc


def resistor_label(colors: list) -> str | None:
    """Returns resistance value with or without tolerance"""

    band_colors: list = [
        'black',
        'brown',
        'red',
        'orange',
        'yellow',
        'green',
        'blue',
        'violet',
        'grey',
        'white'
    ]

    tolerance: dict = {
        'grey': 0.05,
        'violet': 0.1,
        'blue': 0.25,
        'green': 0.5,
        'brown': 1,
        'red': 2,
        'gold': 5,
        'silver': 10
    }

    suffixes: list = [
        'giga',
        'mega',
        'kilo'
    ]

    resistance: int = 0

    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        value_1, value_2, multiplier, tolerance_value = band_colors.index(colors[0]), band_colors.index(colors[1]), band_colors.index(colors[2]), tolerance[colors[3]]
        multiplier: int = 10 ** multiplier
        resistance: int = ((value_1 * 10) + value_2) * multiplier
    
    if len(colors) == 5:
        value_1, value_2, value_3, multiplier, tolerance_value = band_colors.index(colors[0]), band_colors.index(colors[1]), band_colors.index(colors[2]), band_colors.index(colors[3]), tolerance[colors[4]]
        multiplier: int = 10 ** multiplier
        resistance: int = ((value_1 * 100) + (value_2 * 10)  + value_3) * multiplier

    if resistance >= 1_000_000_000:
        resistance: str = str(resistance / 1_000_000_000)
        resistance: str = resistance.strip('.0')
        return f'{resistance} {suffixes[0]}ohms ±{tolerance_value}%'
    if resistance >= 1_000_000:
        resistance: str = str(resistance / 1_000_000)
        resistance: str = resistance.strip('.0')
        return f'{resistance} {suffixes[1]}ohms ±{tolerance_value}%'
    if resistance >= 1_000:
        resistance: str = str(resistance / 1_000)
        resistance: str = resistance.strip('.0')
        return f'{resistance} {suffixes[2]}ohms ±{tolerance_value}%'
    if resistance < 1_000:
        return f'{trunc(resistance)} ohms ±{tolerance_value}%'
    return None