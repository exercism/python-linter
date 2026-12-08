def line_up(name, number):
    num = number%100
    suffix ={ 0: 'th', 1: 'st', 2: 'nd', 3: 'rd', 4: 'th', 
             5: 'th', 6: 'th', 7: 'th', 8: 'th', 9: 'th', 0: 'th'}

    if 10 <= num < 20:
        return f"{name}, you are the {number}th customer we serve today. Thank you!"

    num = num%10
    return f"{name}, you are the {number}{suffix[num]} customer we serve today. Thank you!"
