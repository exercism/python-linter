def resistor_label(colors):
    color_value = {
        'black': 0, 'brown': 1, 'red': 2, 'orange': 3, 'yellow': 4,
        'green': 5, 'blue': 6, 'violet': 7, 'grey': 8, 'white': 9
    }
    dif_value={
        'grey' : '±0.05%','violet':'±0.1%','blue':'±0.25%','green':'±0.5%',
        'brown':'±1%','red':'±2%','gold':'±5%','silver':'±10%','black':None
    }
    if len(colors)==4:
        colors.insert(0,'black')
    elif len(colors)==1:
        return f'{color_value[colors[0]]} ohms'
    om = color_value[colors[3]]
    dif = dif_value[colors[4]]
    a, b,c = colors[:3]
    total = (color_value[a] * 100 + color_value[b]*10 + color_value[c]) * 10**om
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
        return f'{total} ohms {dif}'
    return f'{val:g} {unit} {dif}'
    pass
