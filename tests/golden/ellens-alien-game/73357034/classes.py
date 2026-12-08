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
    total_aliens_created=0
    def __init__(self,x,y):
        self.x_coordinate=x
        self.y_coordinate=y
        self.health=3
        Alien.total_aliens_created=Alien.total_aliens_created+1

        
    
        
    def hit(self):
        self.health=self.health-1
        if self.health<=0:
            self.health=0

    def is_alive(self):
        if self.health>0:
            return True
        else:
            return False
    def teleport(self,x,y):
        self.x_coordinate=x
        self.y_coordinate=y

    def collision_detection(self,object):
        pass

    
def new_aliens_collection(start_pos):
    total_aliens=len(start_pos)
    alien_list=[0]*total_aliens
    for i in range(len(start_pos)):
        alien_list[i]=Alien(*start_pos[i])
    return alien_list
        
            
           

        
        
#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

