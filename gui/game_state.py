from edges import Board, Bishop, Canon, Queen, King, Peon, Knight, Rook, Zombie, Catapult
from algo import MinimaxAI

def create_test_board() -> Board:
    board = Board(board={}, turn="w")
    placements = [
        ((5, 0), Bishop, "w"),
        ((2, 0), Canon, "w"),  
        ((3, 0), Queen, "w"),  
        ((4, 0), King, "w"),
        ((1, 0), Knight, "w"),   
        ((6, 0), Knight, "w"),
        ((0, 0), Catapult, "w"),
        ((7, 0), Rook, "w"),
        ((4, 1), Zombie, "w"),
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
        ((0, 7), Catapult, "b"),
        ((7, 7), Rook, "b"),
        ((4, 6), Zombie, "b"),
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

def _opponent_turn(turn: str) -> str:
    return "b" if turn == "w" else "w"

def _board_differs(current: Board, candidate: Board) -> bool:
    if set(current.board.keys()) != set(candidate.board.keys()):
        return True
    for pos, piece in current.board.items():
        other = candidate.board.get(pos)
        if other is None or other.color != piece.color or type(other) is not type(piece):
            return True
    return False


def _captured_squares(current: Board, candidate: Board) -> set[tuple[int, int]]:
    return {pos for pos in current.board if pos not in candidate.board}

class GameState:
    def __init__(self, board: Board | None = None, ai_color: str | None = "b", ai_depth: int = 2) -> None:
        self.board = board if board is not None else create_test_board()
        self.selected_pos: tuple[int, int] | None = None
        self.legal_boards: list[Board] = []

        # Sets up AI colour, search depth and max search depth
        self.ai_color = ai_color
        self.ai = MinimaxAI(max_depth=ai_depth) if ai_color else None
        self.ai_depth = ai_depth

        # Win condition state player or ai or None
        self.winner: str | None = self.check_game_over()

    # Checks for win condition (either king has been captured)
    def check_game_over(self) -> str | None:
        has_white_king = any(
            isinstance(p, King) and p.color == "w" for p in self.board.board.values()
        )
        has_black_king = any(
            isinstance(p, King) and p.color == "b" for p in self.board.board.values()
        )
        if not has_black_king:
            return "player"
        if not has_white_king:
            return "ai"
        return None

    # Reset for the game, clears everything
    def reset(self) -> None:
        self.board = create_test_board()
        self.selected_pos = None
        self.legal_boards = []
        self.winner = self.check_game_over()

    # AI turn is not player turn
    def is_ai_turn(self) -> bool:
        return self.ai is not None and self.board.turn == self.ai_color

    def make_ai_move(self) -> None:

        # Checks if the game is over
        if self.winner is not None:
            return
        
        # Checks for AI turn
        if not self.is_ai_turn():
            return

        # Clear any stale selection/highlights before AI makes a move
        self.selected_pos = None
        self.legal_boards = []

        _, best_move = self.ai.minimax(
            self.board,
            depth=self.ai_depth,
            maximizing_the_player=True,
        )

        if best_move is None:
            return

        committed = best_move.copy()
        if not committed.contagion_applied:
            committed.contagion()
        committed.turn = _opponent_turn(self.board.turn)
        self.board = committed
        self.winner = self.check_game_over()

    def handle_click(self, pos: tuple[int, int]) -> None:

        # Checks if the game is over and ignore any further inputs
        if self.winner is not None:
            return

        # Checks for AI turn
        if self.is_ai_turn():
            return
        
        clicked_piece = self.board.board.get(pos)

        # First click selects a friendly piece and compute its candidate boards
        if self.selected_pos is None:
            if clicked_piece is not None and clicked_piece.color == self.board.turn:
                self.selected_pos = pos
                self.legal_boards = clicked_piece.next()
            return

        # Reclicking the already selected piece deselects it
        if pos == self.selected_pos:
            self.selected_pos = None
            self.legal_boards = []
            return

        # Click another friendly piece to switch the selected peice
        if clicked_piece is not None and clicked_piece.color == self.board.turn:
            self.selected_pos = pos
            self.legal_boards = clicked_piece.next()
            return

        moving_piece = self.board.board.get(self.selected_pos)
        if moving_piece is None:
            self.selected_pos = None
            self.legal_boards = []
            return

        # Figures out if the move is a normal move, Canon shot, or sling
        for candidate in self.legal_boards:
            dest_piece = candidate.board.get(pos)
            is_normal_move = (
                dest_piece is not None
                and dest_piece.color == self.board.turn
                and isinstance(dest_piece, moving_piece.__class__)
                and self.selected_pos not in candidate.board
            )
            captured = _captured_squares(self.board, candidate)
            is_canon_fire = (
                isinstance(moving_piece, Canon)
                and candidate.board.get(self.selected_pos) is not None
                and pos in captured
            )
            is_catapult_sling = (
                isinstance(moving_piece, Catapult)
                and candidate.board.get(self.selected_pos) is not None
                and dest_piece is not None
                and dest_piece.color == self.board.turn
                and pos != self.selected_pos
                and _board_differs(self.board, candidate)
            )
            if is_normal_move or is_canon_fire or is_catapult_sling:
                committed = candidate.copy()
                # Applies contagion if it hasnt been done before flipping turn
                if not committed.contagion_applied:
                    committed.contagion()
                committed.turn = _opponent_turn(self.board.turn)
                committed.contagion_applied = False
                self.board = committed
                self.selected_pos = None
                self.legal_boards = []
                self.winner = self.check_game_over()
                return

    def get_highlight_squares(self) -> tuple[set[tuple[int, int]], set[tuple[int, int]]]:
        """
        Returns (move_squares, fire_squares) for the currently selected piece.
        """
        move_squares: set[tuple[int, int]] = set()
        fire_squares: set[tuple[int, int]] = set()

        if self.selected_pos is None or not self.legal_boards:
            return move_squares, fire_squares

        selected_piece = self.board.board.get(self.selected_pos)

        for candidate in self.legal_boards:
            # Canon diagonal shot: piece stays at selected_pos, enemy/cleared squares disappear
            if isinstance(selected_piece, Canon) and self.selected_pos in candidate.board:
                for pos in self.board.board:
                    if pos != self.selected_pos and pos not in candidate.board:
                        fire_squares.add(pos)
                continue

            # Normal move or Catapult sling: a piece appears on a new/different square
            for pos, piece in candidate.board.items():
                if pos == self.selected_pos:
                    continue
                prev_piece = self.board.board.get(pos)
                if prev_piece is None or prev_piece.color != piece.color or type(prev_piece) is not type(piece):
                    move_squares.add(pos)

        return move_squares, fire_squares


