def eat_ghost(power_pellet_active, touching_ghost):
    return power_pellet_active and touching_ghost

print(eat_ghost(False , True))

def score(touching_power_pellet, all_dots_eaten):
    return touching_power_pellet or all_dots_eaten
print(score(True, True))

def lose( power_pellet_active , touching_ghost):
    return touching_ghost and not power_pellet_active
print(lose(False, True))

def win( all_dots_eaten , touching_ghost , power_pellet_active ):
    return all_dots_eaten and not lose( touching_ghost , power_pellet_active )
print(win(False, True, False))
# False because the player touch a ghost