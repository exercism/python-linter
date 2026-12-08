"""Functions for implementing the rules of the classic arcade game Pac-Man."""


def eat_ghost(power_pellet_active, touching_ghost):
    """Verify that Pac-Man can eat a ghost if he is empowered by a power pellet.

    Parameters:
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Can a ghost be eaten?

    """
    pacman_eat = False

    if (power_pellet_active == True and touching_ghost == True):
        pacman_eat = True
        return pacman_eat
    else : 
        pacman_eat = False
        return pacman_eat
    
def score(touching_power_pellet, touching_dot):
    """Verify that Pac-Man has scored when a power pellet or dot has been eaten.

    Parameters:
        touching_power_pellet (bool): Is the player touching a power pellet?
        touching_dot (bool): Is the player touching a dot?

    Returns:
        bool: Has the player scored or not?

    """
    pacman_scores = False

    if (touching_power_pellet == True or touching_dot == True):
        pacman_scores = True
        return pacman_scores
    else :
        return pacman_scores
        
    


def lose(power_pellet_active, touching_ghost):
    """Trigger the game loop to end (GAME OVER) when Pac-Man touches a ghost without his power pellet.

    Parameters:
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player lost the game?
    """

    pacman_lose = False

    if (power_pellet_active == False and touching_ghost == True):
        pacman_lose = True
        return pacman_lose
    else :
        return pacman_lose
        
    


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    """Trigger the victory event when all dots have been eaten.

    Parameters:
        has_eaten_all_dots (bool): Has the player "eaten" all the dots?
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player won the game?
    """
    pacman_win = False

    if (has_eaten_all_dots == False): #Are dots eaten?
        return pacman_win

    if (has_eaten_all_dots == True): #Dots are eaten, pellet active, is it touching ghost?
        if (power_pellet_active == True and touching_ghost == True or False):
            pacman_win = True
            return pacman_win

    if (has_eaten_all_dots == True and touching_ghost == True): #Dots eaten, ghost touched
        return pacman_win
        
    if (has_eaten_all_dots == True and touching_ghost == False):
        pacman_win = True
        return pacman_win
        

            
    if (has_eaten_all_dots == True):
        if (power_pellet_active == False and touching_ghost == False):
            pacman_win = True
            return pacman_win
    
