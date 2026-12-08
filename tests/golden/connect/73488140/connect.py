from dataclasses import dataclass

EMPTY = "."
PLAYER_X = "X"
PLAYER_O = "O"


@dataclass(frozen=True)
class Field:
    row: int
    col: int


class ConnectGame:
    def __init__(self, board: str) -> None:
        self.board: list[list[str]] = [line.split() for line in board.splitlines()]
        self.empty_fields: set[Field] = set()
        self.explored_X_fields: set[Field] = set()
        self.explored_O_fields: set[Field] = set()

    def get_winner(self) -> str:
        for idx in range(len(self.board[0])):
            if winner := self._search(Field(0, idx), self.board[0][idx], False):
                return winner
        for idx in range(len(self.board)):
            if winner := self._search(Field(idx, 0), self.board[idx][0], True):
                return winner
        return ""

    def _search(
        self,
        current_field: Field,
        player: str,
        horizontal: bool,
    ) -> str | None:
        explored_player_fields = (
            self.explored_X_fields if player == PLAYER_X else self.explored_O_fields
        )

        if (
            current_field in explored_player_fields
            or current_field in self.empty_fields
        ):
            return None

        current_field_value = self.board[current_field.row][current_field.col]
        is_last_row = current_field.row == len(self.board) - 1
        is_last_col = current_field.col == len(self.board[0]) - 1

        # Search function started on, or wondered onto an empty field
        if current_field_value == EMPTY:
            self.empty_fields.add(current_field)
            return None

        explored_player_fields.add(current_field)

        # This field belongs to the other player
        if current_field_value != player:
            return None

        # The player reached the other side
        if (is_last_row and player == current_field_value and not horizontal) or (
            is_last_col and player == current_field_value and horizontal
        ):
            return player

        is_first_row = current_field.row == 0
        is_first_col = current_field.col == 0

        fields_around: list[Field] = []
        if not is_last_col:  # EAST
            fields_around.append(Field(current_field.row, current_field.col + 1))
        if not is_last_row:  # SOUTH EAST
            fields_around.append(Field(current_field.row + 1, current_field.col))
        if not is_first_col and not is_last_row:  # SOUTH WEST
            fields_around.append(Field(current_field.row + 1, current_field.col - 1))
        if not is_first_col:  # WEST
            fields_around.append(Field(current_field.row, current_field.col - 1))
        if not is_first_row:  # NOTH WEST
            fields_around.append(Field(current_field.row - 1, current_field.col))
        if not is_first_row and not is_last_col:  # NORTH EAST
            fields_around.append(Field(current_field.row - 1, current_field.col + 1))

        for field in (
            field
            for field in fields_around
            if field not in explored_player_fields and field not in self.empty_fields
        ):
            if winner := self._search(field, player, horizontal):
                return winner

        return None
