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
    health=3
    total_aliens_created=0
    
    def __init__(self, coordinate_x, coordinate_y):
        self.x_coordinate=coordinate_x
        self.y_coordinate=coordinate_y
        Alien.total_aliens_created += 1
        
    
    def hit(self):
        self.health-=1

    def is_alive(self):
        if self.health>0:
            return True
        else:
            return False

    def teleport(self,coordinate_telep_x, coordinate_telep_y):
        self.x_coordinate=coordinate_telep_x
        self.y_coordinate=coordinate_telep_y

    def collision_detection(self,other_object):
        pass

    def increment_number(self):
        # Increment the 'number' class variable by 1.
        MyClass.total_aliens_created += 1

def new_aliens_collection(coord_list):
    l=[]
    for coord in coord_list:
        l.append(Alien(coord[0],coord[1]))
    return l
#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

