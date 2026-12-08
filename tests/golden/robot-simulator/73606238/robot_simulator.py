# Globals for the directions
# Change the values as you see fit
EAST = 1
NORTH = 2
WEST = 3
SOUTH = 4

from collections import deque

class Robot:
    
    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self._turn_loop = deque([NORTH, EAST, SOUTH, WEST])
        while direction != self._turn_loop[0]:
            self._turn_loop.rotate(1)
            
        self._x_pos = x_pos
        self._y_pos = y_pos

    
    @property
    def coordinates(self):
        """Expose as a tuple whenever accessed externally."""
        return (self._x_pos, self._y_pos)

    @property
    def direction(self):
        """Expose as a tuple whenever accessed externally."""
        return self._turn_loop[0]
        
    def move(self, instructions):
        for instruction in instructions:
            if instruction == "A":
                if self.direction == NORTH:
                    self._y_pos += 1
                elif self.direction == SOUTH:
                    self._y_pos -= 1
                elif self.direction == EAST:
                    self._x_pos += 1
                elif self.direction == WEST:
                    self._x_pos -= 1
            elif instruction == "R":
                self._turn_loop.rotate(-1)
            elif instruction == "L":
                self._turn_loop.rotate(1)
            else:
                raise ValueError(f"Unknown instruction: {instruction}")
        