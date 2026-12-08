"""Solution to Ellen's Alien Game exercise."""
# from dataclasses import dataclass, field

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
    
    def __init__(self,x_coordinate, y_coordinate):
        self.x_coordinate: int = x_coordinate
        self.y_coordinate: int = y_coordinate
        self.health: int = 3
        Alien.total_aliens_created += 1
    
    
    def hit(self) -> None:
        self.health -= 1
    
    def is_alive(self) -> bool:
        return self.health > 0
    
    def teleport(self, new_x_coordinate: int, new_y_coordinate:int) -> None:
        self.x_coordinate = new_x_coordinate
        self.y_coordinate = new_y_coordinate
    
    def collision_detection(self,other_object) -> None:
        pass



#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

def new_aliens_collection(aliens):
    return [alien 
            if type(Alien) is Alien 
            else Alien(*alien) 
            for alien in aliens]