NORTH = lambda x, y: (x, y + 1)
EAST = lambda x, y: (x + 1, y)
SOUTH = lambda x, y: (x, y - 1)
WEST = lambda x, y: (x - 1, y)

DIRS = (NORTH, EAST, SOUTH, WEST)
NAMES = ("N", "E", "S", "W")
COMMANDS = {"R", "L", "A"}


class Robot:
    """Робот на целочисленной плоскости.

    - direction — функция, смещающая координаты в текущем направлении.
    - coordinates — текущая позиция (x, y).
    """

    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self._validate_direction(direction)
        self.dir_index = DIRS.index(direction)
        self.coordinates = (x_pos, y_pos)

    def __repr__(self) -> str:
        return f"{self.coordinates} {NAMES[self.dir_index]}"

    @property
    def direction(self):
        return DIRS[self.dir_index]

    def move(self, commands: str) -> None:
        """Выполнить последовательность команд: R — направо, L — налево, A — шаг вперёд."""
        self._validate_commands(commands)
        for cmd in commands:
            if cmd == "A":
                x, y = self.coordinates
                self.coordinates = DIRS[self.dir_index](x, y)
            else:
                self._turn(cmd)

    def _turn(self, side: str) -> None:
        """Повернуть в заданную сторону"""
        delta = 1 if side == "R" else -1 # "L"
        self.dir_index = (self.dir_index + delta) % len(DIRS)

    def _validate_direction(self, direction) -> None:
        if direction not in DIRS:
            raise ValueError("Недопустимое направление")

    def _validate_commands(self, commands: str) -> None:
        invalid = set(commands) - COMMANDS
        if invalid:
            raise ValueError(f"Недопустимые команды: {invalid}")
