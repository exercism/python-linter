def flatten(iterable):
    return_list = []

    for val in iterable:
        if(type(val) == list or type(val) == tuple):
            return_list.extend(flatten(val))
        else:
            return_list.append(val)
    
    return [w for w in return_list if w is not None ]


