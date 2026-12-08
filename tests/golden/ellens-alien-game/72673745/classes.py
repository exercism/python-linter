"""Solution to Ellen's Alien Game exercise."""


class Alien:
    """Create an Alien object with location x_coordinate and y_coordinate.

    Attributes:
        (class) total_aliens_created (int): Total number of Alien instances.
        x_coordinate (int): Position on the x-axis.
        y_coordinate (int): Position on the y-axis.
        health (int): Number of health points.

    Methods:
        hit(): Decrement Alien health by one point.
        is_alive(): Return a boolean for if Alien is alive (if health is > 0).
        teleport(new_x_coordinate, new_y_coordinate): Move Alien object to new coordinates.
        collision_detection(other): Implementation TBD.

    """
    total_aliens_created = 0
    
    x_coordinate = 0
    y_coordinate = 0
    health = 3
    
    def __init__(self, x_coordinate, y_coordinate):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        Alien.total_aliens_created += 1
        return

    def hit(self):
        if self.health > 0:
            self.health -= 1

        return

    def is_alive(self):
        return self.health > 0

    def teleport(self, x, y):
        self.x_coordinate = x
        self.y_coordinate = y
        return

    def collision_detection(self, other_object):
        pass

    
        
#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

def new_aliens_collection(alien_positions):
    """
    Creates a collection of aliens at the positions specified and returns the list of them

    input: a list of tuples with x,y coordinates

    return: list of Alien objects with positioned at the specified alien positions requested.
    
    """
    
    aliens = []
    for alien_position in alien_positions:
        new_alien = Alien(alien_position[0], alien_position[1])
        aliens.append(new_alien)

    return aliens
        