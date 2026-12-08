def rebase(input_base, digits, output_base):
    if input_base<2:
        raise ValueError("input base must be >= 2")
    if output_base<2:
        raise ValueError("output base must be >= 2")
    if any([input_base<=dig or dig<0 for dig in digits]):
        raise ValueError("all digits must satisfy 0 <= d < input base")

    number=0
    for pos,dig in enumerate(reversed(digits)):
        number+=input_base**(pos)*dig
    base_detector=0
    max_digit=0
    while number>base_detector:
        max_digit+=1
        base_detector=output_base**(max_digit)
       
    out_put_list=[]
    for rev_ind in reversed(range(max_digit)):
        for num in range(0,output_base+1):
            if num*output_base**(rev_ind)>number:
                new_index=num-1
                out_put_list.append(new_index)
                number=number-new_index*output_base**(rev_ind)
                break
    if out_put_list:
        return out_put_list
    return [0]
    
                
                
        
    
    
        
        
        
    
