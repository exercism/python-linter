def square(number):
    if  number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    grains = pow(2,number-1)
    print(f"the number of grains on square",number,"is",grains)     
    return grains
print(square(15))

def total():
    x = sum(square(n) for n in range(1,65))
    return x
  
y = total()
    

print(f"the total of grains is", y)