from edges import Board, Bishop, Canon, Queen, King, Peon, Knight, Rook


def create_test_board() -> Board:
    board = Board(board={}, turn="w")
    placements = [
        ((5, 0), Bishop, "w"),
        ((2, 0), Canon, "w"),  
        ((3, 0), Queen, "w"),  
        ((4, 0), King, "w"),
        ((1, 0), Knight, "w"),   
        ((6, 0), Knight, "w"),
        ((0, 1), Peon, "w"),
        ((1, 1), Peon, "w"),
        ((2, 1), Peon, "w"),
        ((3, 1), Peon, "w"),
        ((5, 1), Peon, "w"),
        ((6, 1), Peon, "w"),
        ((7, 1), Peon, "w"),

        ((5, 7), Bishop, "b"),
        ((2, 7), Canon, "b"),  
        ((3, 7), Queen, "b"),  
        ((4, 7), King, "b"), 
        ((1, 7), Knight, "b"),
        ((6, 7), Knight, "b"),
        ((0, 7), Rook, "b"),
        ((7, 7), Rook, "b"),
        ((0, 6), Peon, "b"),
        ((1, 6), Peon, "b"),
        ((2, 6), Peon, "b"),
        ((3, 6), Peon, "b"),
        ((5, 6), Peon, "b"),
        ((6, 6), Peon, "b"),
        ((7, 6), Peon, "b"),
    ]
    
    for pos, cls, color in placements:
        board.board[pos] = cls(color, board, pos)
    return board


class GameState:
    def __init__(self, board: Board | None = None) -> None:
        self.board = board if board is not None else create_test_board()
        self.selected_pos: tuple[int, int] | None = None
        self.legal_boards: list[Board] = []