"""Solution to Ellen's Alien Game exercise."""


class Alien:
    """Create an Alien object with location x_coordinate and y_coordinate."""
    total_aliens_created = 0 # Class attribute of total no. of Alien instances
    
    def __init__(self, x_coordinate: int, y_coordinate: int, health=3):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = health
        Alien.total_aliens_created += 1
        
    def hit(self):
        self.health -= 1

    def is_alive(self):
        """Return if health status if 0 or not"""
        return True if self.health > 0 else False

    def teleport(self, new_x: int, new_y: int):
        self.x_coordinate = new_x
        self.y_coordinate = new_y

    def collision_detection(self, other_object):
        """Return True if x and y coordinates of both 
        the objects are the same (To be implemented...)"""
        ...
        
# Standalone Function - stores every created object in a list
def new_aliens_collection(alien_start_positions: list):
    """Returns a list containing all the instantiated objects"""
    store_objects = [] # Store each alien object in this list
    
    for position in alien_start_positions:
        x_coordinate, y_coordinate = position[0], position[1]
        store_objects.append(Alien(x_coordinate, y_coordinate))
    return store_objects