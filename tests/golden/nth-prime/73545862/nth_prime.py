def prime(number):
    if number == 0:
        raise ValueError("there is no zeroth prime")
    pierwsza = 2
    która = 1
    if number == 1:
        return 2
    liczba = 3
    while która != number:
        for n in range(2, int(liczba ** 0.5) + 1):
            if liczba % n == 0:
                break
        else:
            pierwsza = liczba
            która += 1
        liczba += 2
    return pierwsza
