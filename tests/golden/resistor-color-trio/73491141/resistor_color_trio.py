def label(colors):
    color = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
    value = f'{color.index(colors[0])}{color.index(colors[1])}'
    if value[-1] is '0':
        value = value[:-1]
    value = int(value)
    
    exponent = color.index(colors[2])
    if exponent > 8:
        return f'{value} gigaohms'
    if exponent > 5:
        return f'{value} megaohms'
    if exponent > 3:
        return f'{value}0 kiloohms'
    if exponent > 1:
        return f'{value} kiloohms'
    if exponent == 1:
        return f'{value}0 ohms'
    return f'{value} ohms'
