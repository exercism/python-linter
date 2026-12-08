def resistor_label(colors):
    band_colors = ['black','brown','red','orange','yellow','green','blue','violet','grey','white'] #index is the band value
    tolerance ={'grey':'0.05%',
                'violet':'0.1%',
                'blue':'0.25%',
                'green':'0.5%',
                'brown':'1%',
                'red':'2%',
                'gold':'5%',
                'silver':'10%'
    }

    total_value = 0
    if colors and colors[0] == 'black':
        return '0 ohms'
    if len(colors) == 4:
        total_value = (
            (band_colors.index(colors[0])*10
            + band_colors.index(colors[1]))
            *(10**band_colors.index(colors[2]))
        )
        tolerance_value = tolerance[colors[3]]
    if len(colors) == 5:
        total_value = (
            (band_colors.index(colors[0])*100
            + band_colors.index(colors[1])*10
            + band_colors.index(colors[2]))
            *(10**band_colors.index(colors[3]))
        )
        tolerance_value = tolerance[colors[4]]

    if total_value >= 1_000_000_000:
        total_value /= 1_000_000_000
        ohm_suffix = 'giga'
    elif total_value >= 1_000_000:
        total_value /= 1_000_000
        ohm_suffix = 'mega'
    elif total_value >= 1_000:
        total_value /= 1_000
        ohm_suffix = 'kilo'
    else: ohm_suffix = ''

    if total_value.is_integer(): total_value = int(total_value)
    return f'{total_value} {ohm_suffix}ohms ±{tolerance_value}'
