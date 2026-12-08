"""Solution to Ellen's Alien Game exercise."""


class Alien:
    """Create an Alien object with location x_coordinate and y_coordinate."""
    total_aliens_created = 0
    health = 3
    
    def __init__(self, x_coordinate, y_coordinate):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3
        Alien.total_aliens_created += 1
    
    def hit(self):
        if self.health > 1:
            self.health -= 1
            return f"Remaining Healt: {self.health}"
        if self.health == 1:
            self.health -= 1
            return "Alien is dead"        
        if self.health == 0:
            return "Alien already dead"            

    def is_alive(self):
        return (
            self.health if self.health > 0 else False
        )
        
    def teleport(self,x_coordinate,y_coordinate):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate

    def collision_detection(x_coordinate,y_coordinate):
        pass

def new_aliens_collection(alien_start_positions):
    lista=[]
    for alieni in alien_start_positions:
        lista.append(Alien(*alieni))
    return lista


