colore = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
def color_code(color):
    global colore
    for i in range(len(colore)) :
        if colore[i] == color :
            return i

def colors():
    global colore
    return colore
