# Globals for the directions
# Change the values as you see fit
EAST = (1,0)
NORTH = (0,1)
WEST = (-1,0)
SOUTH = (0,-1)


class Robot:
    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.direction = direction
        self.x_pos = x_pos
        self.y_pos = y_pos

    def turn_right(self):
        turning_right = {
            NORTH: EAST,
            EAST: SOUTH,
            SOUTH: WEST,
            WEST: NORTH,}
        self.direction = turning_right[self.direction]

    def turn_left(self):
        turning_left = {
            NORTH: WEST,
            WEST: SOUTH,
            SOUTH: EAST,
            EAST: NORTH,}
        self.direction = turning_left[self.direction]

    def advance(self):
        self.x_pos += self.direction[0]
        self.y_pos += self.direction[1]

    def move(self, movements):
        for move in movements:
            if move == "R":
                self.turn_right()
            elif move == "L":
                self.turn_left()
            elif move == "A":
                self.advance()

    def coordinates(self):
        return (self.x_pos, self.y_pos)

    def direction(self):
        return self.direction
