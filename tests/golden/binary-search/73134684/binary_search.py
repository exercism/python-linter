def find(search_list, value):
    lenth = len(search_list)
    left = 0 
    right = lenth
     
    while left < right:
        middle = (left + right) //2
        if value > search_list[middle]:
            left = middle +1
            right = right
            middle = (left + right) //2
        elif value < search_list[middle]:
            left = left 
            right = middle
            middle = (left + right) //2
        else:
            return middle

    raise ValueError("value not in array")