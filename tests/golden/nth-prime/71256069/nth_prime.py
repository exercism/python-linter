def prime(number):
    if number==0:
        raise ValueError("there is no zeroth prime")
    primes = []
    test_number = 2
    while len(primes)<number:
        if test_number==2:
            primes.append(2)
            test_number+=1
        else:
            for prime in primes:
                if test_number%prime ==0:
                    break
                if prime == primes[-1] and test_number%prime!=0:
                    primes.append(test_number)
            test_number+=1
    return primes[-1]
                
            
             
        
