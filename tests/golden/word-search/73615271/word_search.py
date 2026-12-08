"""Locate words hidden in a word-search puzzle."""


class Point:
    """Represent a coordinate in the puzzle grid."""

    def __init__(self, x: int, y: int) -> None:
        """Create a point from x and y coordinates."""
        self.x = x
        self.y = y

    def __eq__(self, other: "Point") -> bool:
        """Return whether two points represent the same location."""
        return self.x == other.x and self.y == other.y

    def __repr__(self) -> str:
        """Return a string representation of the object."""
        return f"({self.x},{self.y})"


class WordSearch:
    """Search for words in a word-search puzzle."""

    def __init__(self, puzzle: list[str]) -> None:
        """Initialize the puzzle grid."""
        self.puzzle = [" " * (len(puzzle[0]) + 2)]
        self.puzzle.extend(" " + line + " " for line in puzzle)
        self.puzzle.append(self.puzzle[0])

    def search(self, word: str) -> tuple[Point, Point] | None:
        """Return the coordinates of a word's first and last letters."""
        last_index = len(word) - 1
        directions = [
            (-1, -1),
            (-1, 0),
            (-1, 1),
            (0, -1),
            (0, 1),
            (1, -1),
            (1, 0),
            (1, 1),
        ]
        for row, line in enumerate(self.puzzle[1:-1]):
            for column, char in enumerate(line[1:-1]):
                if char == word[0]:
                    for direction in directions:
                        y_offset, x_offset = direction
                        if (
                            0 <= row + (y_offset * last_index) < len(self.puzzle) - 1
                            and 0
                            <= column + (x_offset * last_index)
                            < len(self.puzzle[0]) - 1
                            and all(
                                word[index]
                                == self.puzzle[row + 1 + index * y_offset][
                                    column + 1 + index * x_offset
                                ]
                                for index in range(1, last_index + 1)
                            )
                        ):
                            return (
                                Point(column, row),
                                Point(
                                    column + last_index * x_offset,
                                    row + last_index * y_offset,
                                ),
                            )

        return None