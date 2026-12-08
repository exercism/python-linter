def commands(binary_str):

    mylist = list(binary_str)

    items = ["reverse","jump","close your eyes","double blink","wink"]
    
    ret = [] 
    for i,item in enumerate(mylist):
        if i==0: 
            if item=="1":
                reverse = True
            else:
                reverse = False
            continue
        if item=="1":
            ret.append(items[i])

    if reverse: 
        return ret
    else: 
        ret.reverse() 
        return ret
    

    
            
    
        
