"""Solution to Ellen's Alien Game exercise."""

def new_aliens_collection(alien_list): 
    return list(Alien(x_coordinate,y_coordinate) for x_coordinate,y_coordinate in alien_list)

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

    def hit(self):
        if self.health > 0:
            self.health -= 1
            
    def is_alive(self):
        return self.health > 0

    def teleport(self, x_coordinate, y_coordinate):
        if self.x_coordinate != x_coordinate:
            self.x_coordinate = x_coordinate   

        if self.y_coordinate != y_coordinate:
            self.y_coordinate = y_coordinate
            
    def collision_detection(_1,_2):
        return None