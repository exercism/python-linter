def largest_product(series, size):

    if (len(series)) < size:
        raise ValueError("span must not exceed string length")

    if size < 0:
        raise ValueError("span must not be negative")

    if not series.isdigit():
       raise ValueError("digits input must only contain digits") 

    list_of_nums = []
    highestValue = 0
    
    for x in range(len(series)-(size-1)):
        temp_value = 1
        for j in range(size):
            temp_value *= int(series[x+j])
        if temp_value > highestValue:
            highestValue = temp_value
    return highestValue
    # pass
