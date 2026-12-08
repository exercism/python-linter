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

    def __init__(self, coordx, coordy):
        self.x_coordinate = coordx
        self.y_coordinate = coordy
        self.health = 3
        Alien.total_aliens_created = self.total_aliens_created + 1

    def hit(self):
        self.health = self.health - 1

        if self.health < 0:
            self.health = 0

    def is_alive(self):
        return self.health > 0

    def teleport(self, coordx, coordy):
        self.x_coordinate = coordx
        self.y_coordinate = coordy

    def collision_detection(some_object, someObjkect):
        pass

#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates
def new_aliens_collection(coords):
    alienList = []
    
    for coord in coords:
        alienList.append(Alien(coord[0], coord[1]))

    return alienList
