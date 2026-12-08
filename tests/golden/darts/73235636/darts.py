"""Contient des fonctions en lien avec le jeu de Dart."""
def score(x, y):
    """Calcule les points scorés par un tire au jeu de Dart."""
    distance_carré = x*x + y*y
    # Comparer au carré de la distance
    if 100 < distance_carré:
        return 0
    if 25 < distance_carré:
        return 1
    if 1 < distance_carré:
        return 5
    return 10