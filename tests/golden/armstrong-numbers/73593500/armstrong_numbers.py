import math

def is_armstrong_number(number):
    digits=len(str(number))
    number_string=str(number)
    n=digits
    sum=0
    if( number>0):
         for x in number_string:
            y=int(x)
            sum+=y**digits
         if(sum==number):
            return True
         else:
            return False
    else:
        return True
        