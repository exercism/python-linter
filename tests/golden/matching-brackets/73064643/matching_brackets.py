def is_paired(input_string):
    bracket=[]
    bracket_down=[]
    for index,value in enumerate(input_string):
        if( value == '{' or value == '[' or value == '(' ):
            bracket.append(value)
        if(bracket!=[] and (( value == ']' and bracket[-1] == '[' )or( value == '}' and bracket[-1] == '{' ) or (value == ')' and bracket[-1] == '(' ))):
            bracket.pop(-1)
        elif(value == ')' or value == '}' or value == ']' ):
            bracket_down.append(value)
    return bracket == [] and bracket_down==[]
        