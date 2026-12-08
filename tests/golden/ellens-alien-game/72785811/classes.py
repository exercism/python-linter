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

    total_aliens_created = 0

    def __init__(self, location1, location2=None):
        """
        define initial characteristics of Alien -> initial location and health

        Parameters: location1 (int): x-coordinate of the alien's initial location
                    location2 (int): y-coordinate of the alien's initial location

                    additionally, if location1 is a tuple or list, it will be unpacked to get the x and y coordinates

        Output: x_coordinate (int) of alien
                y_coordinate (int) of alien
                health (int) -> starting health of alien
        """
        if type(location1) == tuple or type(location1) == list: # this is case Alien((x, y)) was called
            coordinates = (location1[0], location1[1])
        else:                                                   # this is case Alien(x, y) was called
            coordinates = (location1, location2)
        self.x_coordinate = coordinates[0]
        self.y_coordinate = coordinates[1]
        self.health = 3
        Alien.total_aliens_created += 1

    def hit(self):
        """
        Alien has been hit, its health decreases of 1

        No input required

        Output -> health (int): updated alien health after one hit
        """
        if self.health > 0:
            self.health -= 1
        return self.health

    def is_alive(self):
        """
        Checking if alien is still alive (if health is greater than zero)

        No input required

        Output -> (bool):   True if alien is alive
                            False if alien is dead
        """
        return self.health > 0

    def teleport(self, new_coordinate1, new_coordinate2=None):
        """
        Move Alien object to new coordinates

        Input ->    new_coordinates (list or tuple): contains pair of x and y new coordinates

        Output ->   x_coordinate (int) -> new x coordinate
                    y_coordinate (int) -> new y coordinate
        """
        if type(new_coordinate1) == tuple or type(new_coordinate1) == list: # this is case Alien.teleport((x, y)) was called
            new_coordinates = new_coordinate1
        else:                                                               # this is case Alien.teleport(x, y) was called
            new_coordinates = (new_coordinate1, new_coordinate2)
        self.x_coordinate = new_coordinates[0]
        self.y_coordinate = new_coordinates[1]
        return self.x_coordinate, self.y_coordinate

    def collision_detection(object1, object2=None):
        """
        To be implemented in the future, when we have more objects in the game
        """
        pass

    

et = Alien((2, 5))
print("ET:")
print(f"x coordinate: {et.x_coordinate}")
print(f"y coordinate: {et.y_coordinate}")
print(f"Health: {et.health}")
print(f"Health after first hit: {et.hit()}")
print(f"Health after second hit: {et.hit()}")
print(f"Health after third hit: {et.hit()}")
print(f"Health after fourth hit: {et.hit()}\n")

pred = Alien((4, 9))
print("PREDATOR")
print(f"Health:  {pred.health}\n")

print("Checking who is alive:")
print(f"ET is alive? {et.is_alive()}")
print(f"PREDATOR is alive? {pred.is_alive()}\n")

print("PREDATOR teleports to (-2, 0) ")
print(f"New location: {pred.teleport((-2, 0))}\n")

print("Checking how many aliens were created:")
print(Alien.total_aliens_created)
new_alien = Alien((0, 0))
print("Now I've created a new alien\nTotal number of aliens:")
print(Alien.total_aliens_created)

#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates
def new_aliens_collection(coordinates):
    """
    A function that creates new aliens given a list of coordinates

    Parameters ->   coordinates (list[tuple]): list of pairs (x, y) of new coordinates, each for a new alien to be created

    Output ->       list of new aliens 
    """
    list_aliens = [Alien(coord) for coord in coordinates]
    return list_aliens

print("\nCreating a new collection of aliens at coordinates: [(1, 2), (3, 4), (5, 6)]")
new_aliens = new_aliens_collection([(1, 2), (3, 4), (5, 6)])
for alien in new_aliens:
    print(f"ALIEN{new_aliens.index(alien)+1}")
    print(f"X: {alien.x_coordinate}, Y: {alien.y_coordinate}")
print(f"Aliens added: {len(new_aliens)}")
print(f"Total number of aliens created: {Alien.total_aliens_created}")