"""Solution to Ellen's Alien Game exercise."""
def new_aliens_collection():
    alien1 = Alien(2,0)
    print(alien1.x_coordinate)
    hit()
    is_alive()
    teleport()
    alien2 = Alien()
    alien2.collision_detection()
    
    
def new_aliens_collection(positions):    
        list_of_aliens = []
        for position in positions:
            res = Alien(*position)
            list_of_aliens.append(res)
        return list_of_aliens         
     
        
    
    
    
    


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

    def __init__ (self,x_coordinate,y_coordinate,health=3):
        self.health = health
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        Alien.total_aliens_created += 1


    def hit(self):
        self.health -= 1
        pass

    def is_alive(self):
        if self.health > 0:
            return True
        else:
            return False
    def teleport(self,x_coordinate,y_coordinate):
        self.x_coordinate = -1
        self.y_coordinate = -4
        pass
    def collision_detection(self,health):
        
        pass
    def total_alien(self):
        total = 0
        Alien.total += 1
        
            


            
        
                
            
            
            
        
        
        
        
    
    

#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

