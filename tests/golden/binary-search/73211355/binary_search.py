def find(search_list, value):
    length=len(search_list)
    if length==0:
        raise ValueError("value not in array")
    low=0
    high=length-1
    while low<high:
        middle_index=(low+high+1)//2
        middle_value=search_list[middle_index]


        if middle_value>value:
            low=low
            high=middle_index-1

        elif middle_value<value:
            low=middle_index+1
            high=high
        elif middle_value==value:
            return middle_index

    if search_list[low]==value:
        return low
    else:
        raise ValueError("value not in array")
