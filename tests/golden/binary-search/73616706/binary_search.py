def find(search_list, value):
    new_list = sorted(search_list)
    ini = 0
    max = len(search_list) - 1

    while ini <= max: 
        total = ini + max
        mid = total // 2
        if value == new_list[mid]:
            return mid
        elif value > new_list[mid]:
            ini = mid + 1
        else:
            max = mid - 1
        

    raise ValueError ("value not in array")
        
        
