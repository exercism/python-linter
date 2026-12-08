def find(search_list, value):
    left = 0
    right = len(search_list)-1
    while left <= right:
        mid = (right + left)//2
        mid_value = search_list[mid]

        if (value == mid_value):
            return mid
            break
        elif (value < mid_value):
            right = mid - 1
        else:
            left = mid + 1
    raise ValueError("value not in array")
