from edges import Zombie

def zombie_amt(board):
    """
    Heuristic that will help by rewarding the AI for having more friendly Zombies on the board.
    """
    # Counts the number of Zombies that are friendly
    friendly_zombie_counter = sum(
        1 for piece in board.board.values()
        if isinstance(piece, Zombie) and piece.color == board.turn
    )

    # Reward based on the number of friendly Zombies
    final_score = friendly_zombie_counter * 100  # Assign a fixed final_score for each Zombie

    return final_score
