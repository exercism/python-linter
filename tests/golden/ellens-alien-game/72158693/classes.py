class Alien:
    """Create an Alien object with location x_coordinate and y_coordinate.

    Attributes:
        total_aliens_created (int): Total number of Alien instances.
        x_coordinate (int): Position on the x-axis.
        y_coordinate (int): Position on the y-axis.
        health (int): Number of health points.

    Methods:
        hit(): Decrement Alien health by one point.
        is_alive(): Return True if Alien is alive.
        teleport(): Move Alien to new coordinates.
        collision_detection(): Return None.
    """

    total_aliens_created = 0

    def __init__(self, x_coordinate, y_coordinate):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3
        Alien.total_aliens_created += 1

    def hit(self):
        """Decrement Alien health by one point."""
        self.health -= 1

    def is_alive(self):
        """Return True if Alien is alive."""
        return self.health > 0

    def teleport(self, new_x_coordinate, new_y_coordinate):
        """Move Alien to new coordinates."""
        self.x_coordinate = new_x_coordinate
        self.y_coordinate = new_y_coordinate

    def collision_detection(self, other):
        """Collision detection implementation."""
        pass


def new_aliens_collection(positions):
    """Create Alien objects from a list of coordinate pairs."""
    return [Alien(x, y) for x, y in positions]


# Example usage
if __name__ == "__main__":
    alien = Alien(7, 3)

    print("Alien position:", alien.x_coordinate, alien.y_coordinate)
    print("Alien health:", alien.health)
    print("Is alien alive?", alien.is_alive())

    alien.hit()
    print("Health after hit:", alien.health)

    alien.teleport(10, 20)
    print("New position:", alien.x_coordinate, alien.y_coordinate)

    result = alien.collision_detection(Alien(7, 2))
    print("Collision detection result:", result)

    positions = [(1, 2), (3, 4), (5, 6)]
    aliens = new_aliens_collection(positions)

    print("Number of aliens in collection:", len(aliens))
    print("Total aliens created:", Alien.total_aliens_created)