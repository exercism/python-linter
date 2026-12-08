# Globals for the directions
# Change the values as you see fit

EAST = "EAST"
NORTH = "NORTH"
WEST = "WEST"
SOUTH = "SOUTH"


class Robot:
    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.direction = direction
        self.coordinates = (x_pos,y_pos)

    def move(self,moves):
        dir_list = ["NORTH","WEST","SOUTH","EAST"]
        increment = (0,0)
        for m in range(0,len(moves)):
            if self.direction == NORTH:
                increment = (0,1)
            elif self.direction == EAST:
                increment = (1,0)
            elif self.direction == WEST:
                increment = (-1,0)
            elif self.direction == SOUTH:
                increment = (0,-1)
            if moves[m] == "A":
                self.coordinates = tuple(a + b for a, b in zip(self.coordinates, increment))
            elif moves[m] == "L":
                self.direction = dir_list[(dir_list.index(self.direction) + 1) % 4]
            elif moves[m] == "R":
                self.direction = dir_list[(dir_list.index(self.direction) - 1) % 4]
                
