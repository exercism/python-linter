color_list = ['black', 'brown', 'red', 'orange', 'yellow', 'green', 'blue', 'violet', 'grey', 'white']

tolerance = {'grey': '±0.05%', 'violet': '±0.1%', 'blue': '±0.25%', 'green': '±0.5%', 'brown': '±1%', 'red': '±2%', 'gold': '±5%', 'silver': '±10%'}


def resistor_label(colors):

    if len(colors) == 1:
        return f"{color_list.index(colors[0])} ohms"

    
    if len(colors) == 4:
        third_digit = color_list.index(colors[2])
        result = int(str(color_list.index(colors[0])) + str(color_list.index(colors[1]))) * 10 ** third_digit
                        

    if len(colors) == 5:
        fourth_digit = color_list.index(colors[3])
        result = int(str(color_list.index(colors[0])) + str(color_list.index(colors[1])) + str(color_list.index(colors[2]))) * 10 ** fourth_digit


    if result >= 1000000000:
        return f"{result / 1000000000} gigaohms {tolerance[colors[-1]]}"

    if result >= 1000000:
        return f"{result / 1000000} megaohms {tolerance[colors[-1]]}"

    if result >= 1000:
        val = result / 1000
        if val % 1 == 0:
            val = int(val)
        return f"{val} kiloohms {tolerance[colors[-1]]}"

    if result < 1000:
        return f"{result} ohms {tolerance[colors[-1]]}"

    

    

    
