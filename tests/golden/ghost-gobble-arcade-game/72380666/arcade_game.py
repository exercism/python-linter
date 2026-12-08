def eat_ghost(pastille, fantôme):
    return pastille and fantôme

def score(pastille, point):
    return pastille or point

def lose(pastille, fantôme):
    return not pastille and fantôme

def win(tous_les_points, pastille, fantôme):
    return tous_les_points and not (not pastille and fantôme)
