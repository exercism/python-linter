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

    def __init__(self, x_coordinate, y_coordinate, health):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = health
        self.total_aliens_created += 1

    def hit(self):
        self.health -= 1

    def is_alive(self):
        self.health > 0


    def teleport(self, new_cordinate):
        self.x_coordinate = new_cordinate[0]
        self.y_coordinate = new_cordinate[1]
        return self.x_coordinate, self.y_coordinate

    def collision_detection(other):
        pass

alien = Alien(2, 0, 1)
print(alien.health)

alien_one = Alien(5, 1, 0)
print(alien_one.total_aliens_created)
#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

