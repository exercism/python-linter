pnum=[2,3,5,7]
def prime(num):
    global pnum
    if num<=0:
        raise ValueError('there is no zeroth prime')
    i=pnum[-1]+2
    while len(pnum)<num:
        isp=1
        for j in pnum :
            if j*j > i :
                break
            if not i%j:
                isp=0
                break
        if isp:
            pnum.append(i)
        i+=2
        if not i%5:
            i+=2
    return pnum[num-1]
def factors(value):
    global pnum
    i,result=0,[]
    while value>1:
        if len(pnum)==i:prime(i+1)
        if value%pnum[i]==0:
            result.append(pnum[i])
            value//=pnum[i]
        else:
            i+=1
    return result
