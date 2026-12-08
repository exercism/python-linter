def is_armstrong_number(number):
    num_list = [char for char in str(number)]
    result = 0
    for i in range(len(num_list)-1,-1,-1):
        result += int(num_list[i]) ** (len(num_list))
    return result == number
    
    
    
    
        