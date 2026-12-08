def classify(number):
    suma = 0
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")
    for n in range(1, number):
        if number % n == 0:
            suma = suma + n
        else:
            suma = suma
    if number == suma:
        return "perfect"
    elif number < suma:
        return "abundant"
    else:
        return "deficient"

        