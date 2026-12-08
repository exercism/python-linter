"""Functions for implementing the rules of the classic arcade game Pac-Man."""


def eat_ghost(power_pellet_active: bool, touching_ghost: bool):

    power_pellet_active(bool) == False
    touching_ghost(bool) == True

    """Verify that Pac-Man can eat a ghost if he is empowered by a power pellet.

    Parameters:
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Can a ghost be eaten?

    """
    return power_pellet_active and touching_ghost


def score(touching_power_pellet: bool, touching_dot: bool):

    touching_power_pellet(bool) == True
    touching_dot(bool) == True

    """Verify that Pac-Man has scored when a power pellet or dot has been eaten.

    Parameters:
        touching_power_pellet (bool): Is the player touching a power pellet?
        touching_dot (bool): Is the player touching a dot?

    Returns:
        bool: Has the player scored or not?

    """

    return touching_power_pellet or touching_dot


def lose(power_pellet_active, touching_ghost):

    power_pellet_active(bool) == False
    touching_ghost(bool) == True

    """Trigger the game loop to end (GAME OVER) when Pac-Man touches a ghost without his power pellet.

    Parameters:
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player lost the game?
    """

    return touching_ghost and power_pellet_active


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):

    has_eaten_all_dots(bool) == False
    power_pellet_active(bool) == True
    touching_ghost(bool) == False

    """Trigger the victory event when all dots have been eaten.

    Parameters:
        has_eaten_all_dots (bool): Has the player "eaten" all the dots?
        power_pellet_active (bool): Does the player have an active power pellet?
        touching_ghost (bool): Is the player touching a ghost?

    Returns:
        bool: Has the player won the game?
    """

    return has_eaten_all_dots and power_pellet_active and touching_ghost
