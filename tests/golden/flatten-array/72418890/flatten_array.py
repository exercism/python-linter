#Flatten Array
def flatten(iterable):
    output =[]
    for items in iterable: 
        output.append(items)
    perform=True
    while perform:
        new_output=[]
        perform=False
        for items in output:
            if str(type(items)) != "<class 'list'>" and items!=None:
                new_output.append(items)
            if str(type(items))== "<class 'list'>":
                new_output.extend(items)
                perform = True
            output=[]
            for items in new_output:
                output.append(items )

    return new_output
