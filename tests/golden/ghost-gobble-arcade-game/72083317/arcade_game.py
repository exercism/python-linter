power_pellet_active="super pastille active"
touching_ghost="touche un fantôme"
def eat_ghost(power_pellet_active, touching_ghost):
 if power_pellet_active and touching_ghost==True:
    return True
 else:
    return False
score=0
def score(touching_power_pellet, touching_dot):
 if touching_power_pellet == True:
    return True
 elif touching_dot == True:
     return True
     print(score+1)
 else:
    return False
def lose(power_pellet_active, touching_ghost):
    if power_pellet_active == False and touching_ghost == True:
     return True
    else:
     return False
def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    if has_eaten_all_dots == True and lose == False:
     return True
    elif has_eaten_all_dots == True and power_pellet_active == True:
     return True
    elif has_eaten_all_dots and touching_ghost == True and power_pellet_active == False:
     return False
    if has_eaten_all_dots == True:
     return True
    else:
     return False