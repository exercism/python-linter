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

    health = 3
    total_aliens_created = 0

    def __init__(self, coordinates):
        self.x_coordinate = coordinates[0]
        self.y_coordinate = coordinates[1]
        Alien.total_aliens_created += 1

    def hit(self):
        Alien.health -= 1

    def is_alive(self):
        return Alien.health > 0

    def teleport(self, coordinates):
        self.x_coordinate = coordinates[0]
        self.y_coordinate = coordinates[1]

    def collision_detection(self):
        pass

#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates
def new_aliens_collection(aliens_coords):
    for count, coords in enumerate(aliens_coords):
        alien = Alien(coords)

alien_start_positions = [(4, 7), (-1, 0)]
aliens = new_aliens_collection(alien_start_positions)

for alien in aliens:
    print(alien.x_coordinate, alien.y_coordinate)