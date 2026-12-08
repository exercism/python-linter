def leap_year(year):
    if(year%100==0) : 
        if((year/100)%4==0) : return True
        else : return False
    if(year%4==0 ) : return True
    
    
    return False
