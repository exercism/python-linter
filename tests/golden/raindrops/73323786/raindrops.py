def convert(n):
    sound = []
    if n % 3 == 0:
        sound.append("Pling")
    if n % 5 == 0:
        sound.append("Plang")
    if n % 7 == 0:
        sound.append("Plong")

    if sound == []:
        return str(n)
    else:
        return "".join(sound)
