
def square(number):
   global mytotal
   if number < 1 or number > 64 :
        raise ValueError("square must be between 1 and 64")
   return 2**(number-1)
  
      

def total():
    mytotal = sum([square(i) for i in range(1,65)])
    return  mytotal