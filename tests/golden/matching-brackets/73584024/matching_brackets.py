def is_paired(input_string):
    pairing = {
        ")" : "(",
        "]" : "[",
        "}" : "{"
              }

    input_list = [char for char in list(input_string) if char in pairing.keys() or char in pairing.values()]
    open_list = []

    for char in input_list:
        if char in pairing.keys():
            if not open_list or open_list[-1] != pairing[char]:
                return False

            open_list.pop()

        else:
            open_list.append(char)
            
    return not open_list
    
        