def is_valid(isbn):
    clean=[]
    if isbn=='':
        return False
    for number in isbn[:-1]:
        if number=='-':
            continue 
        if number.isdigit():
            clean.append(int(number))
        else:
            return False
    if isbn[-1]=='X':
        clean.append(10)
    elif isbn[-1].isdigit():
        clean.append(int(isbn[-1]))
    else:
        return False
    if len(clean)==10:
        num =10
        count=0
        for val in clean:
            count+=val*num
            num-=1           
        if count%11==0:
            return True
        else:
            return False
    else:
        return False
