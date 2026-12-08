prime_num=[2,3]
def prime(num):
    global prime_num
    if num<=0:
        raise ValueError('there is no zeroth prime')
    i=prime_num[-1]+2
    while len(prime_num)<num:
        if all(i%j for j in prime_num):
            prime_num.append(i)
        i+=2
    return prime_num[num-1]