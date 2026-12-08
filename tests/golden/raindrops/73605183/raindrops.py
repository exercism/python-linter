def convert(number):
    number = int(number)
    raindrop = ""
    success = False
    if number % 3 == 0:
        raindrop += "Pling"
        success = True
    if number % 5 == 0:
        raindrop += "Plang"
        success = True
    if number % 7 == 0:
        raindrop += "Plong"
        success = True
    if success == False:
        raindrop = str(number)
    return raindrop
    
