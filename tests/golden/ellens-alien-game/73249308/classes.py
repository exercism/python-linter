from typing import ClassVar


class Alien:

    x_coordinate: int
    y_coordinate: int
    total_aliens_created: ClassVar[int] = 0


    def __init__(self, x_coordinate: int, y_coordinate: int) -> None:
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3

        Alien.total_aliens_created += 1


    def hit(self) -> None:
        self.health -= 1


    def is_alive(self) -> bool:

        return 0 < self.health < 4


    def teleport(self, x_coordinate: int, y_coordinate: int) -> None:

        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate

    
    def collision_detection(*args) -> None:
        pass


def new_aliens_collection(alien_start_positions: list[tuple]) -> list[Alien]:

    created_aliens = []
    for position in alien_start_positions:
        alien = Alien(position[0], position[1])
        created_aliens.append(alien)

    return created_aliens