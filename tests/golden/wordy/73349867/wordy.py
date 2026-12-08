def answer(question):
    array = []
    mass = question[:-1].split()
    
    for i in mass:
        try:
            array.append(int(i))
        except:
            if i in ["plus", "minus", "cubed", "multiplied", "divided"]:
                array.append(i)
    
    if "cubed" in array:
        raise ValueError("unknown operation")
    
    while len(array) != 1:
        if len(array) < 3 or not isinstance(array[0],int) or not isinstance(array[2],int)  :
            raise ValueError("syntax error")
        
        match array[1]:
            case "plus":
                array[0] += array[2]
            case "minus":
                array[0] -= array[2]
            case "multiplied":
                array[0] *= array[2]
            case "divided":
                array[0] //= array[2]
        del array[1:3]
        
    return array[0]