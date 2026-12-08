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
    # Class level variable, ALL instances can access/modify
    total_aliens_created: int = 0

    def __init__(self, x_coordinate: int, y_coordinate: int) -> None:
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3
        # Increment the total number of Aliens created, each time we're called
        Alien.total_aliens_created += 1

    def hit(self) -> None:
        self.health = self.health - 1
        if self.health < 0:
            self.health = 0 # Ensure we don't go under zero

    def is_alive(self) -> bool:
        return self.health > 0
    
    def teleport(self, x_coordinate: int, y_coordinate: int) -> None:
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate

    def collision_detection(self, object: Alien) -> bool:
        pass


#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates
def new_aliens_collection(coordinates: list[tuple[int,int]]) -> list[Alien]:
    aliens: list[Alien] = []

    for coord in coordinates:
        aliens.append(Alien(coord[0], coord[1]))

    return aliens
