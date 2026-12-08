from itertools import combinations

def all_combinations(arr):
    result = []
    for r in range(1, len(arr) + 1):
        result.extend(combinations(arr, r))
    return result



def maximum_value(maximum_weight, items):
    #Eliminate overweight item
    valid_item = []
    for i in items:
        if i["weight"] <= maximum_weight:
            valid_item.append(i)
    
    size = len(valid_item)
    if size == 0:
        return 0
    power_set = all_combinations(valid_item)

    max_value = 0
    for i in power_set:
        total_weight = 0
        total_value = 0
        for j in i:
            total_weight += j["weight"]
            if total_weight > maximum_weight:
                break
            total_value += j["value"]
        if total_value > max_value:
            max_value = total_value
    print(max_value)
    return max_value
        
