import abc
import sys


class Piece(abc.ABC):
    def __init__(self, color, board, position):
        assert color in ('w', 'b')
        self.color = color
        self.board = board
        self.position = position

    @abc.abstractmethod
    def next(self):
        return []

    def generate_sliding_moves(self, directions):
        """
        Helps to generate the sliding type moves for pieces like the Bishop, Rook, and Queen.

        """
        x, y = self.position
        boards = []
        for directionX, directionY in directions:
            newX, newY = x + directionX, y + directionY
            while 0 <= newX <= 7 and 0 <= newY <= 7:  # Makes sure it stays within bounds
                theTarget = self.board[newX, newY]
                if theTarget is None:  # Makes sure it is an empty square
                    new_board = self.board.copy()
                    new_board.board[(newX, newY)] = self.__class__(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)
                elif theTarget.color != self.color:  # Capture logic for getting ememy piece
                    new_board = self.board.copy()
                    new_board.capture(newX, newY)
                    new_board.board[(newX, newY)] = self.__class__(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)
                    break  # Stops the sliding move in this direction
                else:  # looks for a friendly piece, which will make it stop sliding
                    break
                newX, newY = newX + directionX, newY + directionY
        return boards


class Bishop(Piece):
    def next(self):
        directions = [(-1, -1), (1, -1), (-1, 1), (1, 1)]  # Dictionairy of all diagonal directions
        return self.generate_sliding_moves(directions)


class Catapult(Piece):
    def next(self):
        x, y = self.position
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1),
                      (1, -1), (1, 0), (1, 1)]
        boards = []

        # Regular moves similar to a king, but it cannot capture
        for directionX, directionY in directions:
            newX, newY = x + directionX, y + directionY
            if 0 <= newX <= 7 and 0 <= newY <= 7:  # Check if it is within bounds
                if self.board[newX, newY] is None:  # Makes sure the catapult cannot capture
                    new_board = self.board.copy()
                    new_board.board[(newX, newY)] = Catapult(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)

        # The sling logic for slinging other peices
        for directionX, directionY in directions:
            adjX, adjY = x + directionX, y + directionY
            if 0 <= adjX <= 7 and 0 <= adjY <= 7:  # Checks the adjacent position within the boundries
                current_adjacent_piece = self.board[adjX, adjY]
                if current_adjacent_piece and current_adjacent_piece.color == self.color:  # If it is a friendly piece
                    flung_x, flung_y = x - directionX, y - directionY  # Starts the fling move from the opposite side of the Catapult
                    while 0 <= flung_x <= 7 and 0 <= flung_y <= 7:  # It will sling it within the bounds
                        theTarget = self.board[flung_x, flung_y]
                        if theTarget is None:
                            new_board = self.board.copy()

                            # Apply Contagion if not already applied
                            if not new_board.contagion_applied:
                                new_board.contagion()

                            # Checks for peon sling to help promote it
                            if isinstance(current_adjacent_piece, Peon) and (flung_y == 7 and current_adjacent_piece.color == 'w' or flung_y == 0 and current_adjacent_piece.color == 'b'):
                                # Promote peon to a zombie
                                new_board.board[(flung_x, flung_y)] = Zombie(current_adjacent_piece.color, new_board, (flung_x, flung_y))
                            else:
                                new_board.board[(flung_x, flung_y)] = current_adjacent_piece.__class__(current_adjacent_piece.color, new_board, (flung_x, flung_y))
                            del new_board.board[(adjX, adjY)]
                            boards.append(new_board)
                        elif theTarget.color != self.color and theTarget.__class__.__name__ != "King":  # Capture the enemy if it is not the King
                            new_board = self.board.copy()
                            new_board.capture(flung_x, flung_y)
                            del new_board.board[(adjX, adjY)]
                            boards.append(new_board)
                        flung_x, flung_y = flung_x - directionX, flung_y - directionY
        return boards


class Canon(Piece):
    def next(self):
        x, y = self.position
        plus_like_directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # Dictionary of orthogonal moves
        diagonal_directions = [(-1, -1), (1, -1), (-1, 1), (1, 1)]  # Dictionary of diagonal firing moves
        boards = []

        # Orthogonal moves logic but it cannot capture
        for directionX, directionY in plus_like_directions:
            newX, newY = x + directionX, y + directionY
            if 0 <= newX <= 7 and 0 <= newY <= 7:  # Checks if it is within the boundries
                if self.board[newX, newY] is None:  # Makes sure that the canon cannot capture while moving
                    new_board = self.board.copy()
                    new_board.board[(newX, newY)] = Canon(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)

        # Diagonal firing logic for the cannon
        for directionX, directionY in diagonal_directions:
            fire_x, fire_y = x + directionX, y + directionY
            cleared_squares = []
            while 0 <= fire_x <= 7 and 0 <= fire_y <= 7:  # Makes sure it is within boundries
                theTarget = self.board[fire_x, fire_y]
                if theTarget:
                    cleared_squares.append((fire_x, fire_y))
                fire_x, fire_y = fire_x + directionX, fire_y + directionY

            # makes sure that the canon can only fire if there is at least one piece that can be removed
            if cleared_squares:
                new_board = self.board.copy()
                for clear_x, clear_y in cleared_squares:
                    new_board.capture(clear_x, clear_y)
                boards.append(new_board)
        return boards


class King(Piece):
    def next(self):
        """
        Generates all the valid moves for the King.
        """
        x, y = self.position
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1),
                      (1, -1), (1, 0), (1, 1)]
        boards = []
        for directionX, directionY in directions:
            newX, newY = x + directionX, y + directionY
            if 0 <= newX <= 7 and 0 <= newY <= 7:  # Check if it is within the bounds
                theTarget = self.board[newX, newY]
                if theTarget is None or theTarget.color != self.color:
                    new_board = self.board.copy()  # Copies the board using the copy function
                    new_board.capture(newX, newY)
                    new_board.board[(newX, newY)] = King(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)
        return boards


class Knight(Piece):
    def next(self):
        x, y = self.position
        moves = [(-2, -1), (-1, -2), (1, -2), (2, -1),
                 (2, 1), (1, 2), (-1, 2), (-2, 1)]  # Dictionairy for the L-shaped moves
        boards = []
        for directionX, directionY in moves:
            newX, newY = x + directionX, y + directionY
            if 0 <= newX <= 7 and 0 <= newY <= 7:  # Checks if it is within the boundries
                theTarget = self.board[newX, newY]
                if theTarget is None or theTarget.color != self.color:
                    new_board = self.board.copy()
                    new_board.capture(newX, newY)
                    new_board.board[(newX, newY)] = Knight(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)
        return boards


class Peon(Piece):
    def next(self):
        x, y = self.position
        direction = 1 if self.color == 'w' else -1  # Logic for making sure that the White moves up and Black moves down
        boards = []

        # Logic for the forward movement of the peon
        newX, newY = x, y + direction
        if 0 <= newY <= 7 and self.board[newX, newY] is None:  # Makes sure that it can only move forward if the square is empty
            new_board = self.board.copy()

            # Apply Contagion if not already applied
            if not new_board.contagion_applied:
                new_board.contagion()

            if newY == 7 and self.color == 'w' or newY == 0 and self.color == 'b':  # Promotion logic for peon once it makes it to the other side
                new_board.board[(newX, newY)] = Zombie(self.color, new_board, (newX, newY))
            else:
                new_board.board[(newX, newY)] = Peon(self.color, new_board, (newX, newY))
            del new_board.board[(x, y)]
            boards.append(new_board)

        # Capture logic for the peon 
        for directionX in [-1, 1]:
            newX, newY = x + directionX, y + direction
            if 0 <= newX <= 7 and 0 <= newY <= 7:
                theTarget = self.board[newX, newY]
                if theTarget and theTarget.color != self.color:  # Captures the enemy piece
                    new_board = self.board.copy()

                    # Apply Contagion if not already applied
                    if not new_board.contagion_applied:
                        new_board.contagion()

                    if newY == 7 and self.color == 'w' or newY == 0 and self.color == 'b':  # Promotion on capture if it makes it to the other side
                        new_board.board[(newX, newY)] = Zombie(self.color, new_board, (newX, newY))
                    else:
                        new_board.board[(newX, newY)] = Peon(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)

        return boards


class Queen(Piece):
    def next(self):
        directions = [(-1, -1), (1, -1), (-1, 1), (1, 1),  # Dictionairy for the diagonal moves
                      (0, -1), (0, 1), (-1, 0), (1, 0)]    # Dictionairy for the vertical and horizontal moves
        return self.generate_sliding_moves(directions)


class Rook(Piece):
    def next(self):
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # Dictionairy for the vertical and horizontal moves
        return self.generate_sliding_moves(directions)


class Zombie(Piece):
    def next(self):
        x, y = self.position
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # Dictionairy for Orthogonal/plus like moves
        boards = []

        for directionX, directionY in directions:
            newX, newY = x + directionX, y + directionY
            if 0 <= newX <= 7 and 0 <= newY <= 7:
                theTarget = self.board[newX, newY]
                if theTarget is None or theTarget.color != self.color:  # logic for capturing the enemy or move to an empty square
                    new_board = self.board.copy()
                    new_board.capture(newX, newY)
                    new_board.board[(newX, newY)] = Zombie(self.color, new_board, (newX, newY))
                    del new_board.board[(x, y)]
                    boards.append(new_board)

        return boards

class Board:
    pieces = {
        'B': Bishop,
        'C': Canon,
        'F': Catapult,
        'K': King,
        'N': Knight,
        'P': Peon,
        'Q': Queen,
        'R': Rook,
        'Z': Zombie,
    }

    def __init__(self, board=None, turn=None):
        self.check(board)
        self.board = board or {}
        self.turn = turn
        self.contagion_applied = False

    @classmethod
    def check(cls, board):
        for x, y in board.keys():
            assert 0 <= x <= 7
            assert 0 <= y <= 7

    @classmethod
    def from_string(cls, txt):
        """
        Initializes the board from a string.

        Parameters
        ----------
        txt: str
            The string input to parse.

        Returns
        -------
        result: Board
            The Board object created from the input.
        """
        lines = txt.strip().split('\n')

        # Gets the turn'w' or 'b' from the first line of the file 
        turn, _, _, _ = lines[0].split()

        # Finds the board section that tell us about the positions
        starting_index = lines.index('{') + 1
        ending_index = lines.index('}')

        # Parses through the board one by one manually
        board = {}
        for line in lines[starting_index:ending_index]:
            line = line.strip().rstrip(',')
            if not line:
                continue
            position, piece_str = line.split(':')
            position = position.strip()
            piece_str = piece_str.strip().strip("'")
            x, y = cls.convert_the_position(position)
            color, piece_type = piece_str[0], piece_str[1]
            if piece_type in cls.pieces:  # Checks if the piece is valid within the input
                piece_cls = cls.pieces[piece_type]
                board[(x, y)] = piece_cls(color, None, (x, y))  # Initially sets board to None

        # Creates the Board instance
        new_board_instance = cls(board=board, turn=turn)

        # Links each of the pieces to the board instance created above
        for piece in new_board_instance.board.values():
            piece.board = new_board_instance

        return new_board_instance

    @staticmethod
    def convert_the_position(position):
        """Converts a position on the board into a usable coordinate."""
        x = ord(position[0]) - ord('a')  # Converts the column letter to a coordinate number (X)
        y = int(position[1]) - 1         # Converts the  row number to 0-based index coordinate (Y)
        return x, y

    def __getitem__(self, position):
        return self.board.get(position, None)

    def capture(self, x, y):
        if (x, y) in self.board:
            del self.board[(x, y)]

    # def copy(self):
    #     return Board(self.board.copy(), self.turn)

    def copy(self):
        new_board = Board({}, self.turn)
        for pos, piece in self.board.items():
            new_board.board[pos] = piece.__class__(piece.color, new_board, pos)
        new_board.contagion_applied = self.contagion_applied
        return new_board


    def contagion(self):
        """
        Apply the Contagion rule to the board.

        Enemy pieces in a plus like space adjacent to Zombies that are not Kings or other Zombies, 
        are converted into Zombies of the same color as that adjacent Zombie.
        """
        conversions_new = []  # Used to store the pieces that will be converted
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # Dictionary for orthogonal/plus like moves

        for (x, y), piece in self.board.items():
            if isinstance(piece, Zombie) and piece.color == self.turn:  # Makes wure that only the zombies can activate Contagion
                for directionX, directionY in directions:
                    newX, newY = x + directionX, y + directionY
                    if 0 <= newX <= 7 and 0 <= newY <= 7:  # Makes sure it stays within board bounds
                        theTarget = self.board.get((newX, newY))
                        if theTarget and theTarget.color != piece.color and not isinstance(theTarget, (King, Zombie)):
                            conversions_new.append((newX, newY, piece.color))  # Notes down the pieces for conversion

        # Applies all of the nessary conversions
        for x, y, color_new in conversions_new:
            self.board[(x, y)] = Zombie(color_new, self, (x, y))

        self.contagion_applied = True

    def next(self):
        for piece in self.board.values():
            if piece.color == self.turn:
                for board in piece.next():
                    if not board.contagion_applied:
                        board.contagion()
                    yield board
    
        # This will apply contagion to the entire board after the current turn
        if not self.contagion_applied:
            self.contagion()

    def to_string(self):
        board_repr = '{\n'
        for pos, piece in self.board.items():
            x, y = pos
            piece_symbol = next(symbol for symbol, cls in self.pieces.items() if isinstance(piece, cls))
            # This will convert the position coordinates that are generated to a human-readable version
            board_repr += f"  {chr(x + ord('a'))}{y + 1}: '{piece.color}{piece_symbol}',\n"
        board_repr += '}\n'
        return f"{self.turn} 0 0 0\n{board_repr}0\n0\n0\n"

if __name__ == '__main__':
    board = Board.from_string(sys.stdin.read())
    for i, new_board in enumerate(board.next()):
        with open(f'board.{i:03d}', 'w') as f:
            f.write(new_board.to_string())