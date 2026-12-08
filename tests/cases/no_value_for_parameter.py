# checks: no-value-for-parameter, too-many-function-args, arguments-out-of-order
"""Calls with the wrong arguments for functions and classes in the file."""


def area(width, height, scale=1):
    """The area of a rectangle."""
    return width * height * scale


def total(*numbers, start=0):
    """Add numbers to a start value."""
    return sum(numbers, start)


class Robot:
    """A robot with a name and a position."""

    def __init__(self, name, x_pos=0, y_pos=0):
        self.name = name
        self.x_pos = x_pos
        self.y_pos = y_pos

    def move(self, x_pos, y_pos):
        """Move to a new position."""
        self.x_pos = x_pos
        self.y_pos = y_pos

    @staticmethod
    def build(name):
        """Make a robot."""
        return Robot(name)

    def reset(self):
        """Go back to the start."""
        self.move(0)  # [no-value-for-parameter]
        self.move(0, 0, 0)  # [too-many-function-args]
        y_pos, x_pos = self.y_pos, self.x_pos
        self.move(y_pos, x_pos)  # [arguments-out-of-order]
        return Robot.build()  # [no-value-for-parameter]


def run(width, height, sizes, options):
    """Call everything with right and wrong arguments."""
    area(width, height)
    area(width)  # [no-value-for-parameter]
    area(height, width)
    area(1, 2, 3, 4)  # [too-many-function-args]
    area(*sizes)
    area(**options)
    total(1, 2, 3, start=4)
    Robot()  # [no-value-for-parameter]
    Robot("r2", 1, 2, 3)  # [too-many-function-args]
    isinstance(width)  # [no-value-for-parameter]
    return area(height=height, width=width)


def solve(left, operation, right):
    """Apply an operation."""
    return operation(left, right)


def unpack(*args):
    """Unpack a list literal into a call, and pass on *args."""
    stack = []
    solve(*args)
    return solve(*stack)  # [no-value-for-parameter, no-value-for-parameter, no-value-for-parameter]
