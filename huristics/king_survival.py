from edges import King

def king_survival(board):
    """
    Heuristic that evaluates the presence of Kings on the board and then,
    Penalizes if our King is missing,
    and will reward if the enemy King is missing.
    """

    final_score = 0

    # Check if our King and if the enemy King are present on the board
    friend_king_exists = False
    enemy_king_exists = False

    for piece in board.board.values():
        if isinstance(piece, King):
            if piece.color == board.turn:  # friendly King
                friend_king_exists = True
            elif piece.color != board.turn:  # Enemy King
                enemy_king_exists = True

    # Penalizes the AI if our King is not on the board
    if not friend_king_exists:
        return -1000000 

    # Rewards the AI if the enemy King is not on the board
    if not enemy_king_exists:
        return 1000000

    return final_score
