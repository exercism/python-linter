## Make a Function that check if At
def eat_ghost(power_pellet_active,PacMan_touch_a_ghost):
    """
    Very simple function, and I like  name of the variable
    """
    if power_pellet_active == True and PacMan_touch_a_ghost == True:
        return True
    else:
        return False

print(eat_ghost(False,True))

def score(power_pellet_toch, PacMan_toch_a_dot):
    """ Create a new function that takes 2 parameters 
        return True if one of variable is True
    """
    if power_pellet_toch or PacMan_toch_a_dot == True:
       return True
    else:
        return False

print(score(True,True))

# Crewate a new function that takes 2 parameters
def lose(power_pellet_active, PacMan_touching_a_ghost):
    """ Make a function that takes 2 parameters
    and return True if PacMan is touching a ghost and power pellet is not active
    """
    if  power_pellet_active is  not True and PacMan_touching_a_ghost is not False:
        return True
        
    else:
        return False
    

print(lose(False,True))

# Idk why it doesn't working
def win(PacMan_eat_all_dots,power_pellet_active,PacMan_touching_a_ghost):
    """Greate Function  
    It's top 1
    """
    if PacMan_eat_all_dots == False: 
        if power_pellet_active == False:
            return False # False False ...
        
    if PacMan_eat_all_dots == True and power_pellet_active == True:
        return True # True True ...
    
    if PacMan_eat_all_dots == True and power_pellet_active == False and PacMan_touching_a_ghost == False:
        return True # True False False
    
    if  PacMan_eat_all_dots == False and power_pellet_active == True and PacMan_touching_a_ghost == True or False:
        return False # False True True/False
    
    else:
        return False
    
print(win(True,False,False))