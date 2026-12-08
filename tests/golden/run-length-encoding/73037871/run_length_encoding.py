def decode(string):
    output = ""
    number_to_multiply = ""
    for index, value in enumerate(string):
        if is_num(value):
            number_to_multiply += str(value)
        else:
            if number_to_multiply:
                output += (str(value) * int(number_to_multiply))
                number_to_multiply=""
            else:
                output += str(value)
    return str(output)

def is_num(str):
    try:
        test = int(str)
        return True
    except:
        return False
    

def encode(string):
    output = ""
    number_to_multiply = 0
    prev_val = ""

    for index, value in enumerate(string):
        if index == 0: # first
            pass
            
        elif index == 1: # second
            if prev_val == value:
                number_to_multiply = 2
            else:
                output = prev_val
        
        elif index == len(string) -1: # last
            
            if prev_val == value:
                if number_to_multiply>1:
                    output += (str(number_to_multiply+1) + prev_val)
                else:
                    output += "2"+prev_val
            else:
                if number_to_multiply>1:
                    output += (str(number_to_multiply) + prev_val + value)
                else:
                    output += prev_val + value
        
        else: # normal
            if prev_val == value:
                number_to_multiply += 1
            else:
                if number_to_multiply>1:
                    output += (str(number_to_multiply) + prev_val)
                    number_to_multiply =1
                else:
                    output += prev_val

        prev_val = value
    return str(output)