
class ConnectGame:
    """ implement module to play Connect game with diagonal board """
    def __init__(self, board: str):
        """
            init board based on input string into Lists
            board_rows is for player O
            board_columns is for player X
        """
        self.board_rows = board.split('\n')
        self.board_rows = [row.replace(' ','') for row in self.board_rows]
        self.board_columns = [''.join(char) for char in zip(*self.board_rows)]
   

    def convert_board(self, player: str) -> list:
        """fn to convert board to coordinates for player  """
        converted_board = []
        player_board = self.board_rows if player == 'O' else self.board_columns
        self.max_rows = len(player_board)    # used to confirm connection across board
        self.max_cols = len(player_board[0]) # used to confirm start range in 1st row

        for row_index, row in enumerate(player_board):
            for col_index, char in enumerate(row):
                if char == player:
                    converted_board.append([row_index, col_index])

        return converted_board


    def iterate_next_move(self, position: list, coordinates: list) -> bool:

        #remove current position from coordinates to prevent looping
        for index, item in enumerate(coordinates):
            if item == position:
                del coordinates[index]
                break

        if position[0] == self.max_rows - 1:      # reached the end of the board
            return True


        for row_index in range(position[0]-1,position[0]+2):
            for col_index in range(position[1]-1, position[1]+2):

                # handle illegal diagonals
                next_position = [row_index, col_index]
                coordinate_check = [a - b for a, b in zip(position, next_position)]
                if coordinate_check in [[1,1], [-1,-1]]:
                    continue

                if next_position in coordinates:
                    if self.iterate_next_move(next_position, coordinates):
                        return True

        # if no next moves, return false
        return False
    

    def get_winner(self) -> str:
        """
        convert board to coordinate map for each player
        navigate player board using coordinates
        start in first row of player board, check each coordinate for next move
        """

        for player in ['O', 'X']:
            player_board = self.convert_board(player)

            for col_index in range(self.max_cols):  # for each position in first row
                if [0, col_index] in player_board:

                    # move to next position
                    if self.iterate_next_move([0, col_index], player_board):
                        return player

        return ''