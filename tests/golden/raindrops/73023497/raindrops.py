def convert(number):
    if number % 3 == 0 or number % 5 == 0 or number % 7 == 0:
        if number % 3 == 0:
            result = "Pling"
        if number % 5 == 0:
            result = "Plang"
        if number % 7 == 0:
            result = "Plong"
        if number % 3 == 0 and number % 5 == 0:
            result = "PlingPlang"
        if number % 3 == 0 and number % 7 == 0:
            result = "PlingPlong"
        if number % 5 == 0 and number % 7 == 0:
            result = "PlangPlong"
        if number % 3 == 0 and number % 5 == 0 and number % 7 == 0:
            result = "PlingPlangPlong"
    else:
        result = str(number)
    return result
