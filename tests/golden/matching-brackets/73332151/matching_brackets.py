def is_paired(input_string):
    for char in input_string:
        if char not in ["[","]","{","}","(",")"]: 
            input_string=input_string.replace(char, "")
    print(input_string)
    
    paired=True
    if len(input_string)%2==0:
        resized=True
        while input_string != "" and resized:
            resized=False
            for index in range(0,len(input_string)):
                if(input_string[index:index+2]=="()" 
                      or input_string[index:index+2]=="[]" 
                      or input_string[index:index+2]=="{}"):            
                    input_string=input_string[0:index]+input_string[index+2:]
                    resized=True
        else:
            paired=False
    return input_string==""
