"""Functions for implementing the rules of the classic arcade game Pac-Man."""


def eat_ghost(power_pellet_active, touching_ghost):
    supplies = power_pellet_active and touching_ghost
    if supplies == True and True:
        GHOST_IS_EATEN = True
    else:
        GHOST_IS_EATEN = False
    return GHOST_IS_EATEN


def score(touching_power_pellet, touching_dot):
    if touching_power_pellet == True:
        return touching_power_pellet
    if touching_dot == True:
        return touching_dot
    else:
        return touching_power_pellet



def lose(power_pellet_active, touching_ghost):
    if power_pellet_active == True:
        return False
    if power_pellet_active == False:
        return touching_ghost
    """Trigger the game loop to end (GAME OVER) when Pac-Man touches a ghost without his power pellet.

    Parameters:
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player lost the game?
    """

    pass


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    if has_eaten_all_dots == True:
        if touching_ghost == False:
            return True
        if touching_ghost == True:
            if power_pellet_active == True:
                return True
            if power_pellet_active == False:
                return False
    else:
        return False
    """Trigger the victory event when all dots have been eaten.

    Parameters:
        has_eaten_all_dots (bool): Has the player "eaten" all the dots?
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player won the game?
    """

    pass
