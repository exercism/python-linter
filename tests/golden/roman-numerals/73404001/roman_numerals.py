ordinary_number = {1000: "M", 500: "D", 100: "C", 50: "L", 10: "X", 5: "V", 1: "I"}
replace_dict = {"IIII": "IV", "VIIII": "IX", "XXXX": "XL", "LXXXX": "XC", "CCCC": "CD", "DCCCC": "CM"}

def roman(number):
    string_list = []
    temp_list = []
    for key in range(len(str(number))):
        string_list.append(int(str(number)[key]) * (10 ** (len(str(number)) - key - 1)))
    #return string_list
    for number in string_list:
        if number // 1000 > 0:
            temp = number//1000 * ordinary_number[1000]
            temp_list.append(temp)
            continue 
        if 0 < (number // 100) <= 4:
            temp = number // 100 * ordinary_number[100]
            temp_list.append(temp)
            continue 
        if 4 < number // 100 <= 9:
            temp = ordinary_number[500] + (number - 500) // 100 * ordinary_number[100]
            temp_list.append(temp)
            continue 
        if 0 < (number // 10) <= 4:
            temp = number // 10 * ordinary_number[10]
            temp_list.append(temp)
            continue 
        if 4 < number // 10 <= 9:
            temp = ordinary_number[50] + (number - 50) // 10 * ordinary_number[10]
            temp_list.append(temp)
            continue 
        if 0 < (number // 1) <= 4:
            temp = number // 1 * ordinary_number[1]
            temp_list.append(temp)
            continue 
        if 0 < number // 1 <= 9:
            temp = ordinary_number[5] + (number - 5) // 1 * ordinary_number[1]
            temp_list.append(temp)
            continue 
    #return temp_list
    for key, item in replace_dict.items():
        if key in temp_list:
            temp_list[temp_list.index(key)] = item    
    return "".join(temp_list)
    #pass

