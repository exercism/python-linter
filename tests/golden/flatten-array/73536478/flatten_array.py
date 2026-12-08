def flatten(iterable):
    flat = []
    for i in iterable:
        if type(i) == list:
            flat.extend(flatten(i))
        else:
            if i != "null" and i != None:
                flat.append(i)
                
    return flat    