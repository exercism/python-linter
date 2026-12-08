def convert(number):
    number_sounds = []
    rain_sounds = ["Pling", "Plang", "Plong"]
    if number % 3 == 0:
        number_sounds.append("Pling")
    if number % 5 == 0:
        number_sounds.append("Plang")
    if number % 7 == 0:
        number_sounds.append("Plong")
    if number_sounds != []:
        return ''.join(number_sounds)
    return str(number)