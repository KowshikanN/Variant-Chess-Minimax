def attack_defend(board):
    """
    Heuristic that will reward the AI for making sure to reduce the number of enemy pieces and 
    penalizes the AI for losing any pieces.
    """
    # Defines each peice with a value
    piece_values = {
        'P': 3,  
        'N': 7,  
        'B': 5,  
        'R': 5,  
        'Q': 10,  
        'Z': 10,  
        'C': 10, 
        'K': 500, 
    }

    # Calculates the total piece value for the AI and the enemy
    friend_piece_value = 0
    enemy_piece_value = 0

    for piece in board.board.values():
        # Gets the type of piece it is
        piece_type = type(piece).__name__[0]
        # Gets the value of the piece
        piece_value = piece_values.get(piece_type, 0)
        # Adds the value to AI or enemy's total based on the piece color
        if piece.color == board.turn:
            friend_piece_value += piece_value
        else:
            enemy_piece_value += piece_value

    # Calculates the heuristic's final final_score as the difference in each of their piece values
    final_score = (enemy_piece_value - friend_piece_value) * -1

    return final_score
