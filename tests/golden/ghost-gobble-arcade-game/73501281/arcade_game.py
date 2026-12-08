"""Functions for implementing the rules of the classic arcade game Pac-Man."""


def eat_ghost(power_pellet_active, touching_ghost):
    """Verify that Pac-Man can eat a ghost if he is empowered by a power pellet.

    Parameters:
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Can a ghost be eaten?

    """
    return True if power_pellet_active == True and touching_ghost == True else False
    


def score(touching_power_pellet, touching_dot):
    """Verify that Pac-Man has scored when a power pellet or dot has been eaten.

    Parameters:
        touching_power_pellet (bool): Is the player touching a power pellet?
        touching_dot (bool): Is the player touching a dot?

    Returns:
        bool: Has the player scored or not?

    """
    return True if touching_power_pellet is True or touching_dot is True else False
    


def lose(power_pellet_active, touching_ghost):
    """Trigger the game loop to end (GAME OVER) when Pac-Man touches a ghost without his power pellet.

    Parameters:
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player lost the game?
    """
    return True if power_pellet_active is False and touching_ghost is True else False

    


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    """Trigger the victory event when all dots have been eaten.

    Parameters:
        has_eaten_all_dots (bool): Has the player "eaten" all the dots?
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player won the game?
    """
    # if has_eaten_all_dots is True:
    #      return True
    # if lose(power_pellet_active, touching_ghost) is True:
    #     return False
    if has_eaten_all_dots is True: 
        if lose(power_pellet_active, touching_ghost) is False:
            return True
        if lose(power_pellet_active, touching_ghost) is True:
            return False
        return True
    if has_eaten_all_dots is False or lose(power_pellet_active, touching_ghost) is True: 
        return False
    return None
    
    
"""Mistakes"""
# return True if power_pellet_active = True and touching_ghost = True else False - used single '=', which returned SyntaxError: expected 'else' after 'if' expression
# return True if has_eaten_all_dots is True or (power_pellet_active is True and touching_ghost is True) else False: mistake in deciding bool values
# 2:
# if has_eaten_all_dots is True: 
#         return True if lose(power_pellet_active, touching_ghost) is False else True
#     if has_eaten_all_dots is True and lose(power_pellet_active, touching_ghost) is False: 
#         return False
#     return False if has_eaten_all_dots is True and lose(power_pellet_active, touching_ghost) is True else True
#threw an error for true false true and false true true.

# wrote the conditions in a paper, listing true or false against the three, and build the logic around it. looked deep into the errors and found what the code was expecting. It helped me to redesign the code, and to the solution. Took more than 30 minutes, and need to understand bools a bit more.