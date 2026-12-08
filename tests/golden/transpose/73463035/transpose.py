def transpose(text):
    """
    if text == "":
        return ""
    """
    temp_list = text.split("\n")
    temp_len = 0
    count_list = []
    for char in temp_list:
        if len(char) > temp_len:
            temp_len = len(char)
        count_list.append(len(char))
    #temp_len = max(len(char) for char in temp_list)
    #return temp_len

    """
    for i in range(0, len(temp_list)):
        if len(temp_list[i]) < temp_len and i <= count_list.index(temp_len):
            temp = temp_list[i] + (" " * (temp_len - len(temp_list[i])))
            temp_list[i] = temp  
    """
    for i in range(0, len(temp_list)):
        if i < len(temp_list) - 1 and len(temp_list[i]) < max(count_list[i+1:]):
            temp = temp_list[i] + (" " * (max(count_list[i+1:]) - len(temp_list[i])))
            temp_list[i] = temp      
    #return temp_list
    numbered_dict = {}
    transposed_list = []
    #longest_len = 0
    for key_1, char_1 in enumerate(temp_list):
        for key_2, char_2 in enumerate(char_1):
            numbered_dict[(key_2, key_1)] = char_2
        #if len(char_1) > longest_len:
            #longest_len = len(char_1)
    for i in range(temp_len):
        temp = []
        for key in numbered_dict.keys():
            if key[0] == i:
                temp.append(numbered_dict[key])
        temp_2 = "".join(temp)
        transposed_list.append(temp_2)

    """
    temp = transposed_list[-1]

    while temp and temp[-1] == " ":
        temp = temp[:-1]

    transposed_list[-1] = temp
    """
    """
    trimmed = []

    for key, temp in enumerate(transposed_list):
        if len(temp.strip()) == 0:
            trimmed.append(temp)
            continue
        while temp[-1] == " ":
            temp = temp[:-1]
        trimmed.append(temp)   
    """
    """
    trimmed = []

    for key, temp in enumerate(transposed_list):
        if len(temp.strip()) == 0:
            trimmed.append(temp)
            continue
        while temp[-1] == " ":
            temp = temp[:-1]
        trimmed.append(temp) 
    """
    
    return "\n".join(transposed_list)
    
    #pass
