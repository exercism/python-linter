def line_up(name, number):
    a = str(number)
    if a[len(a)-2:] == '11' or a[len(a)-2:] == '12' or a[len(a)-2:] == '13':
        return f"{name}, you are the {a}th customer we serve today. Thank you!"
        
    if a[len(a)-1] == '1' and not a == '11':
        return f"{name}, you are the {a}st customer we serve today. Thank you!"
    
    if a[len(a)-1] == '2' and not a == '12':
        return f"{name}, you are the {a}nd customer we serve today. Thank you!"

    if a[len(a)-1] == '3' and not a == '13':
        return f"{name}, you are the {a}rd customer we serve today. Thank you!"  

    if a[len(a)-2:] == '11' or a[len(a)-2:] == '12' or a[len(a)-2:] == '13':
        return f"{name}, you are the {a}th customer we serve today. Thank you!"

    else:
         return f"{name}, you are the {a}th customer we serve today. Thank you!"
        