"""Fonction CIble"""
def score(x, y):
    """CIBLEE"""
    carré = x**2 + y**2
    if carré <= 1**2 :  
        return 10 
    if carré <= 5**2 : 
        return 5
    if carré <= 10**2 :
        return 1
    return 0
    
