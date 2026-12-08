"""Solution to Ellen's Alien Game exercise."""


class Alien:
    x_coordinate = 0
    y_coordinate = 0
    health = 3
    total_aliens_created = 0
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

    def __init__(self, *args):
        self.x_coordinate = args[0]
        self.y_coordinate = args[1]
        Alien.total_aliens_created = Alien.total_aliens_created + 1

    def hit(self):
        self.health = self.health - 1

    def is_alive(self):
        return self.health > 0

    def teleport(self, *args):
        self.x_coordinate = args[0]
        self.y_coordinate = args[1]

    def collision_detection(self, other_alien):
        print(self, other_alien)
        #return (self.x_coordinate == other_alien.x_coordinate) and (self.y_coordinate == other_alien.y_coordinate)
        return None
            
    pass


#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

def new_aliens_collection(alien_start_positions):
    #print("HI")
    #alien = Alien(2,0)
    #pass

    alien_list = []

    for coordinate in alien_start_positions:
        alien_list.append(Alien(*coordinate))

    return alien_list


    