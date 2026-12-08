def transpose(text):
    splitted_text_lst = text.split("\n")
    new_split_text_lst = []
    placeholders_lst = []
    _aux_placeholoders_lst = []
    
    # calculate the max placeholders
    max_index = 0
    max_len = 0
    length_lst = []
    for index, part in enumerate(splitted_text_lst):
        current_lenght = len(part)
        length_lst.append(current_lenght)
        if current_lenght > max_len: 
            max_len = current_lenght
            max_index = index

    whitespace_index = range(0, max_index)
    # pass to add whitespaces
    for index, part in enumerate(splitted_text_lst):
        current_lenght = length_lst[index]
        max_len_true = max(length_lst[index:])
        if current_lenght < max_len_true and current_lenght < max(length_lst[index:]): 
            part = part + (" "*(max_len_true - current_lenght ))
        new_split_text_lst.append(part)

    # transpose
    for line in new_split_text_lst:
        for index in range(max_len):
            try:
                char = line[index]
            except:
                char = ""            
            try:
                value_lst = placeholders_lst[index]
            except:
                value_lst = ""

            new_value = value_lst + char
            _aux_placeholoders_lst.append(new_value)
        
        placeholders_lst = _aux_placeholoders_lst
        _aux_placeholoders_lst=[]
    
    #placeholders_lst= [part.rstrip() for part in placeholders_lst]
    output="\n".join(placeholders_lst)
    # join
    return output.rstrip()
    
