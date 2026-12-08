def is_paired(input_string):
    if input_string.count('(')==input_string.count(')') and input_string.count('{')==input_string.count('}') and input_string.count('[')==input_string.count(']')  : 
        open=[]
        for i in range(len(input_string)):
            if input_string[i] in ('[','{','('):
                open.append(input_string[i])
            elif input_string[i] in (']','}',')') and i>0 and len(open)>0:
                if input_string[i]==')'and open[-1]=='(' or input_string[i]==']'and open[-1]=='[' or input_string[i]=='}'and open[-1]=='{' : 
                    open.pop(-1)
                else : 
                    return False
            else :
                continue
        if open==[]:
            return True
    return False