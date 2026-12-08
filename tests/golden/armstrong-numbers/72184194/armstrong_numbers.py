def is_armstrong_number(number):
    s=[]
    number_s=str(number)
    tmp=len(number_s)
    for n in number_s:
        s.append(n+'**'+str(tmp))
    s='+'.join(s)
    if eval(s)==number:
        return True
    return False
